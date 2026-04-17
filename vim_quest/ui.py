"""
VimQuest UI: Curses-based terminal rendering module.

Pure rendering — no input handling, no game logic.
"""
import curses
import textwrap
from typing import List, Tuple, Optional

from config import (
    GAME_TITLE, MIN_WIDTH, MIN_HEIGHT,
    COLOR_NORMAL, COLOR_INSERT, COLOR_VISUAL, COLOR_COMMAND,
    COLOR_CURSOR, COLOR_SELECTION, COLOR_STORY, COLOR_HINT,
    COLOR_SUCCESS, COLOR_FAIL,
    COLOR_STATUS_NORMAL, COLOR_STATUS_INSERT, COLOR_STATUS_VISUAL,
    COLOR_TITLE, COLOR_HEADER,
    COLOR_OBJECTIVE_DONE, COLOR_OBJECTIVE_TODO,
    COLOR_XP, COLOR_HP, COLOR_STAR, COLOR_DIALOG, COLOR_MUTED,
    COLOR_TARGET, COLOR_LINE_NUM, COLOR_BOSS,
    MODE_NORMAL, MODE_INSERT, MODE_VISUAL,
    MODE_VISUAL_LINE, MODE_VISUAL_BLOCK, MODE_COMMAND,
    MODE_OPERATOR_PENDING, MODE_REPLACE,
)

# Layout constants
STORY_PANEL_RATIO = 0.35   # ~35% of width for story panel

# Block characters for bars
BLOCK_FULL  = "\u2588"   # █
BLOCK_EMPTY = "\u2591"   # ░
BAR_SEGMENTS = 10

# Star characters
STAR_FULL  = "\u2605"   # ★
STAR_EMPTY = "\u2606"   # ☆

# Box-drawing characters for borders
HLINE = "\u2500"   # ─
VLINE = "\u2502"   # │
TL    = "\u250c"   # ┌
TR    = "\u2510"   # ┐
BL    = "\u2514"   # └
BR    = "\u2518"   # ┘
TT    = "\u252c"   # ┬
BT    = "\u2534"   # ┴
LT    = "\u251c"   # ├
RT    = "\u2524"   # ┤
CROSS = "\u253c"   # ┼


def _cp(pair_id: int) -> int:
    """Return a curses color_pair int, safely."""
    try:
        return curses.color_pair(pair_id)
    except Exception:
        return 0


def _safe_addstr(win, y: int, x: int, text: str, attr: int = 0) -> None:
    """Draw text at (y, x) clipping to window bounds; never raises."""
    try:
        max_y, max_x = win.getmaxyx()
        if y < 0 or y >= max_y or x >= max_x:
            return
        if x < 0:
            text = text[-x:]
            x = 0
        available = max_x - x
        if available <= 0:
            return
        # Avoid writing to the very last cell of the last line (curses quirk)
        if y == max_y - 1 and x + len(text) >= max_x:
            text = text[:available - 1]
        if text:
            win.addstr(y, x, text, attr)
    except curses.error:
        pass


def _fill_line(win, y: int, x: int, width: int, attr: int = 0) -> None:
    """Fill a horizontal run with spaces (useful for highlighted bars)."""
    _safe_addstr(win, y, x, " " * width, attr)


def _center_text(win, y: int, text: str, attr: int = 0) -> None:
    """Draw text centred horizontally in the window."""
    _, max_x = win.getmaxyx()
    x = max(0, (max_x - len(text)) // 2)
    _safe_addstr(win, y, x, text, attr)


def _wrap(text: str, width: int) -> List[str]:
    """Word-wrap text into lines of at most `width` characters."""
    if not text:
        return []
    lines: List[str] = []
    for paragraph in text.split("\n"):
        if paragraph.strip() == "":
            lines.append("")
        else:
            wrapped = textwrap.wrap(paragraph, width=max(1, width))
            lines.extend(wrapped if wrapped else [""])
    return lines


class GameUI:
    """Curses-based terminal UI for VimQuest. Pure rendering."""

    def __init__(self, stdscr):
        self.stdscr = stdscr
        self._flash_msg: str = ""
        self._flash_color: int = 0
        self._flash_frames: int = 0

        # Cached layout values (recomputed on each draw_game call)
        self._height: int = 0
        self._width: int = 0
        self._story_w: int = 0
        self._editor_x: int = 0
        self._editor_w: int = 0

        curses.curs_set(0)  # hide hardware cursor; we paint our own

    # ------------------------------------------------------------------
    # Public helpers
    # ------------------------------------------------------------------

    def check_terminal_size(self) -> bool:
        """Return True if the terminal is at least MIN_WIDTH x MIN_HEIGHT."""
        h, w = self.stdscr.getmaxyx()
        return w >= MIN_WIDTH and h >= MIN_HEIGHT

    def refresh(self) -> None:
        """Refresh the display."""
        try:
            self.stdscr.refresh()
        except curses.error:
            pass

    def clear(self) -> None:
        """Clear the screen."""
        try:
            self.stdscr.clear()
        except curses.error:
            pass

    def flash_message(self, message: str, color_pair: int, duration_frames: int = 30) -> None:
        """Store a flash message for draw_game to render."""
        self._flash_msg = message
        self._flash_color = color_pair
        self._flash_frames = duration_frames

    # ------------------------------------------------------------------
    # Top-level screens
    # ------------------------------------------------------------------

    def draw_title_screen(self, title_art: str, options: list, selected: int) -> None:
        """Draw the title / main-menu screen."""
        try:
            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()

            art_lines = title_art.splitlines() if title_art else []
            art_h = len(art_lines)
            menu_h = len(options) + 2
            total_h = art_h + menu_h + 4
            start_y = max(1, (h - total_h) // 2)

            # ASCII art
            for i, line in enumerate(art_lines):
                _center_text(self.stdscr, start_y + i, line, _cp(COLOR_TITLE) | curses.A_BOLD)

            # Subtitle
            subtitle = f"v  Chronicles of the Editor Mage"
            _center_text(self.stdscr, start_y + art_h + 1, GAME_TITLE, _cp(COLOR_HEADER) | curses.A_BOLD)

            # Menu options
            menu_y = start_y + art_h + 3
            for i, opt in enumerate(options):
                if i == selected:
                    text = f"  >  {opt}  <  "
                    _center_text(self.stdscr, menu_y + i, text, _cp(COLOR_SUCCESS) | curses.A_BOLD | curses.A_REVERSE)
                else:
                    text = f"     {opt}     "
                    _center_text(self.stdscr, menu_y + i, text, _cp(COLOR_NORMAL))

            # Footer hint
            _center_text(self.stdscr, h - 2, "Use j/k or arrows to navigate, Enter to select",
                         _cp(COLOR_MUTED))
            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_chapter_select(self, chapters: list, player, selected: int) -> None:
        """Draw the chapter selection screen."""
        try:
            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()

            header = "  SELECT CHAPTER  "
            self._draw_header_bar(f"  {GAME_TITLE}  ", "Chapter Select")

            box_w = min(70, w - 4)
            box_x = (w - box_w) // 2
            box_y = 3

            # Get completed chapters from player if available
            completed = getattr(player, 'completed_chapters', set()) if player else set()
            chapter_stars = getattr(player, 'chapter_stars', {}) if player else {}

            visible_rows = h - box_y - 4
            # Scroll so selected is always visible
            scroll = max(0, selected - visible_rows + 3)

            _safe_addstr(self.stdscr, box_y, box_x,
                         TL + HLINE * (box_w - 2) + TR, _cp(COLOR_DIALOG))
            for idx in range(min(visible_rows, len(chapters))):
                ch_idx = idx + scroll
                if ch_idx >= len(chapters):
                    break
                ch = chapters[ch_idx]
                row_y = box_y + 1 + idx
                ch_num = ch.get('number', ch_idx + 1)
                ch_title = ch.get('title', f'Chapter {ch_num}')
                stars = chapter_stars.get(ch_num, 0)
                star_str = STAR_FULL * stars + STAR_EMPTY * (3 - stars)
                locked = ch.get('locked', False)

                if locked:
                    line = f"  [LOCKED]  Ch {ch_num:02d}: {ch_title}"
                    attr = _cp(COLOR_MUTED)
                else:
                    line = f"  Ch {ch_num:02d}: {ch_title}"
                    attr = _cp(COLOR_NORMAL)

                if ch_idx == selected and not locked:
                    attr = _cp(COLOR_SUCCESS) | curses.A_BOLD | curses.A_REVERSE

                line = line.ljust(box_w - 12)[:box_w - 12]
                full_line = f"{VLINE}{line}  {star_str}  {VLINE}"
                _safe_addstr(self.stdscr, row_y, box_x, full_line, attr)

            # Fill remaining rows
            for idx in range(min(visible_rows, len(chapters)), visible_rows):
                _safe_addstr(self.stdscr, box_y + 1 + idx, box_x,
                             VLINE + " " * (box_w - 2) + VLINE, _cp(COLOR_DIALOG))

            bottom_y = box_y + 1 + min(visible_rows, len(chapters))
            _safe_addstr(self.stdscr, bottom_y, box_x,
                         BL + HLINE * (box_w - 2) + BR, _cp(COLOR_DIALOG))

            # Stats
            if player:
                xp = getattr(player, 'xp', 0)
                level = getattr(player, 'level', 1)
                name = getattr(player, 'name', 'Mage')
                stats = f"  {name}  |  Level {level}  |  XP: {xp:,}  "
                _center_text(self.stdscr, h - 3, stats, _cp(COLOR_XP) | curses.A_BOLD)

            _center_text(self.stdscr, h - 2,
                         "j/k navigate  Enter select  Esc back",
                         _cp(COLOR_MUTED))
            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_name_entry(self, current_name: str, prompt: str) -> None:
        """Draw the name-entry screen."""
        try:
            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()

            self._draw_header_bar(f"  {GAME_TITLE}  ", "New Game")

            lines = [
                "",
                prompt,
                "",
                f"  {current_name}_",
                "",
                "Press Enter to confirm.",
            ]
            start_y = (h - len(lines)) // 2

            for i, line in enumerate(lines):
                if i == 1:
                    _center_text(self.stdscr, start_y + i, line, _cp(COLOR_STORY) | curses.A_BOLD)
                elif i == 3:
                    _center_text(self.stdscr, start_y + i, line,
                                 _cp(COLOR_SUCCESS) | curses.A_BOLD | curses.A_UNDERLINE)
                else:
                    _center_text(self.stdscr, start_y + i, line, _cp(COLOR_NORMAL))

            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_story_screen(self, text: str, ascii_art: str, continue_prompt: bool = True) -> None:
        """Draw a full-screen story / cutscene screen."""
        try:
            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()

            self._draw_header_bar(f"  {GAME_TITLE}  ", "")

            art_lines = ascii_art.splitlines() if ascii_art else []
            content_w = min(80, w - 4)
            content_x = (w - content_w) // 2
            art_h = len(art_lines)
            text_lines = _wrap(text, content_w)
            total = art_h + (1 if art_h else 0) + len(text_lines)
            start_y = max(2, (h - total) // 2)

            for i, line in enumerate(art_lines):
                _safe_addstr(self.stdscr, start_y + i,
                             content_x + (content_w - len(line)) // 2,
                             line, _cp(COLOR_DIALOG) | curses.A_BOLD)

            text_y = start_y + art_h + (1 if art_h else 0)
            for i, line in enumerate(text_lines):
                _safe_addstr(self.stdscr, text_y + i, content_x, line, _cp(COLOR_STORY))

            if continue_prompt:
                _center_text(self.stdscr, h - 2,
                             "Press Enter or Space to continue...",
                             _cp(COLOR_HINT) | curses.A_BOLD)
            self.stdscr.refresh()
        except curses.error:
            pass

    # ------------------------------------------------------------------
    # Main game screen
    # ------------------------------------------------------------------

    def draw_game(self, engine, challenge: dict, player,
                  story_text: str, objectives: list, hints: list,
                  hint_index: int, message: str = "", flash: str = "") -> None:
        """Render the complete in-game UI."""
        try:
            if not self.check_terminal_size():
                self._draw_resize_prompt()
                return

            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()

            # Layout calculations
            story_w = max(20, int(w * STORY_PANEL_RATIO))
            editor_x = story_w + 1
            editor_w = w - editor_x

            self._height = h
            self._width = w
            self._story_w = story_w
            self._editor_x = editor_x
            self._editor_w = editor_w

            # Row allocation:
            # 0        : header bar
            # 1        : top border (├──┬──┤ style, drawn as part of outer box)
            # 2..h-4   : content rows (story left, editor right)
            # h-3      : vim status line (editor only)
            # h-2      : outer bottom border
            # h-1      : bottom stats bar

            content_top = 2
            content_bottom = h - 3    # last content row (inclusive)
            vim_status_row = h - 3
            stats_row = h - 1

            # Draw outer box
            self._draw_outer_box(h, w, story_w, editor_x)

            # Header bar (row 0)
            ch_title = challenge.get('title', '')
            self._draw_header_bar(f"  {GAME_TITLE}  ", ch_title)

            # Story panel (rows 2..content_bottom-1)
            story_rows = content_bottom - content_top
            self._draw_story_panel(story_text, objectives, hints, hint_index,
                                   story_w, content_top, story_rows)

            # Editor panel
            lines = engine.get_lines() if engine else []
            cursor = engine.get_cursor() if engine else (0, 0)
            mode = engine.get_mode() if engine else MODE_NORMAL
            visual_range = engine.get_visual_range() if engine else None
            cmd_buf = engine.get_command_buffer() if engine else ""

            editor_rows = content_bottom - content_top
            self._draw_editor_panel(lines, cursor, mode, visual_range, cmd_buf,
                                    editor_x, editor_w, content_top, editor_rows,
                                    challenge)

            # Vim status line
            self._draw_vim_status(mode, cursor, cmd_buf,
                                  editor_x, editor_w, vim_status_row)

            # Bottom stats bar
            if player:
                self._draw_stats_bar(player, challenge, stats_row, w)

            # Status / flash message
            effective_flash = flash or (self._flash_msg if self._flash_frames > 0 else "")
            if self._flash_frames > 0:
                self._flash_frames -= 1

            if effective_flash:
                self._draw_flash_overlay(effective_flash, h, w)
            elif message:
                msg_attr = _cp(COLOR_HINT) | curses.A_BOLD
                _safe_addstr(self.stdscr, h - 2,
                             editor_x + 1,
                             message[:editor_w - 2], msg_attr)

            self.stdscr.refresh()
        except curses.error:
            pass

    # ------------------------------------------------------------------
    # Overlay screens
    # ------------------------------------------------------------------

    def draw_challenge_complete(self, stars: int, xp_earned: int,
                                keystrokes: int, par: int) -> None:
        """Draw the challenge-completion overlay."""
        try:
            h, w = self.stdscr.getmaxyx()
            box_w = min(50, w - 4)
            box_h = 12
            box_y = (h - box_h) // 2
            box_x = (w - box_w) // 2

            self._draw_centered_box(box_y, box_x, box_h, box_w,
                                    "CHALLENGE COMPLETE!", _cp(COLOR_SUCCESS) | curses.A_BOLD)

            # Stars row
            stars = max(0, min(3, stars))
            star_str = (STAR_FULL * stars + STAR_EMPTY * (3 - stars))
            star_display = "  ".join(star_str)
            _center_text(self.stdscr, box_y + 3,
                         star_display,
                         _cp(COLOR_STAR) | curses.A_BOLD)

            # Stats
            _center_text(self.stdscr, box_y + 5,
                         f"XP Earned: +{xp_earned}",
                         _cp(COLOR_XP) | curses.A_BOLD)
            par_color = _cp(COLOR_SUCCESS) if keystrokes <= par else _cp(COLOR_HINT)
            _center_text(self.stdscr, box_y + 6,
                         f"Keystrokes: {keystrokes}  |  Par: {par}",
                         par_color)

            if keystrokes <= par:
                _center_text(self.stdscr, box_y + 7,
                             "Perfect efficiency! 3 stars!", _cp(COLOR_SUCCESS))
            elif keystrokes <= int(par * 1.5):
                _center_text(self.stdscr, box_y + 7,
                             "Well done! 2 stars.", _cp(COLOR_HINT))
            else:
                _center_text(self.stdscr, box_y + 7,
                             "Challenge cleared! 1 star.", _cp(COLOR_NORMAL))

            _center_text(self.stdscr, box_y + 9,
                         "Press Enter to continue...",
                         _cp(COLOR_MUTED))
            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_chapter_complete(self, chapter_num: int, title: str,
                              story_outro: str, stars_total: int) -> None:
        """Draw the chapter-completion screen."""
        try:
            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()

            self._draw_header_bar(f"  {GAME_TITLE}  ", f"Chapter {chapter_num} Complete!")

            lines_art = [
                "",
                f"  CHAPTER {chapter_num} COMPLETE  ",
                f"  {title}  ",
                "",
            ]
            content_w = min(70, w - 4)
            content_x = (w - content_w) // 2
            start_y = 3

            for i, line in enumerate(lines_art):
                _center_text(self.stdscr, start_y + i, line,
                             _cp(COLOR_SUCCESS) | curses.A_BOLD)

            star_str = STAR_FULL * min(stars_total, 9) + STAR_EMPTY * max(0, 9 - stars_total)
            _center_text(self.stdscr, start_y + len(lines_art),
                         star_str, _cp(COLOR_STAR) | curses.A_BOLD)

            text_y = start_y + len(lines_art) + 2
            for i, line in enumerate(_wrap(story_outro, content_w)):
                _safe_addstr(self.stdscr, text_y + i, content_x, line, _cp(COLOR_STORY))

            _center_text(self.stdscr, h - 2,
                         "Press Enter to continue...", _cp(COLOR_MUTED))
            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_help_overlay(self, motions: list) -> None:
        """Draw the help overlay showing available motions."""
        try:
            h, w = self.stdscr.getmaxyx()
            box_w = min(62, w - 4)
            box_h = min(len(motions) + 6, h - 4)
            box_y = (h - box_h) // 2
            box_x = (w - box_w) // 2

            self._draw_centered_box(box_y, box_x, box_h, box_w,
                                    "  VIM MOTIONS REFERENCE  ",
                                    _cp(COLOR_HEADER) | curses.A_BOLD)

            col_split = box_w // 2 - 2
            for i, item in enumerate(motions):
                row = box_y + 2 + i
                if row >= box_y + box_h - 2:
                    break
                if isinstance(item, (list, tuple)) and len(item) == 2:
                    motion, desc = item
                else:
                    motion, desc = str(item), ""
                motion_str = f"  {str(motion):<10}"
                desc_str = str(desc)[:col_split]
                _safe_addstr(self.stdscr, row, box_x + 1,
                             motion_str, _cp(COLOR_COMMAND) | curses.A_BOLD)
                _safe_addstr(self.stdscr, row, box_x + 1 + len(motion_str),
                             desc_str, _cp(COLOR_NORMAL))

            _safe_addstr(self.stdscr, box_y + box_h - 2, box_x + 2,
                         "Press any key to close", _cp(COLOR_MUTED))
            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_pause_menu(self, options: list, selected: int) -> None:
        """Draw the pause-menu overlay."""
        try:
            h, w = self.stdscr.getmaxyx()
            box_w = 36
            box_h = len(options) + 6
            box_y = (h - box_h) // 2
            box_x = (w - box_w) // 2

            self._draw_centered_box(box_y, box_x, box_h, box_w,
                                    "  PAUSED  ", _cp(COLOR_HEADER) | curses.A_BOLD)

            for i, opt in enumerate(options):
                row = box_y + 2 + i
                if i == selected:
                    text = f"  >  {opt}  "
                    attr = _cp(COLOR_SUCCESS) | curses.A_BOLD | curses.A_REVERSE
                else:
                    text = f"     {opt}  "
                    attr = _cp(COLOR_NORMAL)
                _center_text(self.stdscr, row, text, attr)

            _safe_addstr(self.stdscr, box_y + box_h - 2, box_x + 2,
                         "j/k navigate  Enter select", _cp(COLOR_MUTED))
            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_game_over(self, art: str) -> None:
        """Draw the game-over screen."""
        try:
            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()
            art_lines = art.splitlines() if art else ["GAME OVER"]
            art_h = len(art_lines)
            start_y = max(1, (h - art_h - 4) // 2)

            for i, line in enumerate(art_lines):
                _center_text(self.stdscr, start_y + i, line,
                             _cp(COLOR_FAIL) | curses.A_BOLD)

            _center_text(self.stdscr, start_y + art_h + 2,
                         "Your quest ends here... for now.", _cp(COLOR_MUTED))
            _center_text(self.stdscr, h - 2,
                         "Press Enter to return to menu.", _cp(COLOR_NORMAL))
            self.stdscr.refresh()
        except curses.error:
            pass

    def draw_victory(self, art: str, stats: dict) -> None:
        """Draw the victory / credits screen."""
        try:
            self.stdscr.erase()
            h, w = self.stdscr.getmaxyx()

            self._draw_header_bar(f"  {GAME_TITLE}  ", "VICTORY!")

            art_lines = art.splitlines() if art else ["YOU WIN!"]
            art_h = len(art_lines)
            content_w = min(70, w - 4)
            content_x = (w - content_w) // 2
            start_y = 2

            for i, line in enumerate(art_lines):
                _center_text(self.stdscr, start_y + i, line,
                             _cp(COLOR_STAR) | curses.A_BOLD)

            stat_y = start_y + art_h + 2
            stat_lines = [
                f"Total XP: {stats.get('total_xp', 0):,}",
                f"Total Stars: {stats.get('total_stars', 0)}",
                f"Chapters Completed: {stats.get('chapters', 0)}",
                f"Total Keystrokes: {stats.get('keystrokes', 0):,}",
                "",
                "Congratulations, Editor Mage!",
                "You have mastered the ancient art of Vim.",
            ]
            for i, line in enumerate(stat_lines):
                attr = (_cp(COLOR_STORY) | curses.A_BOLD) if i >= len(stat_lines) - 2 \
                    else _cp(COLOR_XP) | curses.A_BOLD
                _center_text(self.stdscr, stat_y + i, line, attr)

            _center_text(self.stdscr, h - 2,
                         "Press Enter to return to menu.", _cp(COLOR_MUTED))
            self.stdscr.refresh()
        except curses.error:
            pass

    # ------------------------------------------------------------------
    # Private drawing helpers
    # ------------------------------------------------------------------

    def _draw_resize_prompt(self) -> None:
        """Show a message when the terminal is too small."""
        try:
            h, w = self.stdscr.getmaxyx()
            self.stdscr.erase()
            msg1 = f"Terminal too small! Minimum: {MIN_WIDTH}x{MIN_HEIGHT}"
            msg2 = f"Current: {w}x{h}  —  Please resize your terminal."
            _center_text(self.stdscr, max(0, h // 2 - 1), msg1,
                         _cp(COLOR_FAIL) | curses.A_BOLD)
            _center_text(self.stdscr, min(h - 1, h // 2 + 1), msg2,
                         _cp(COLOR_HINT))
            self.stdscr.refresh()
        except curses.error:
            pass

    def _draw_header_bar(self, left_text: str, center_text: str) -> None:
        """Draw the top header bar (row 0)."""
        try:
            _, w = self.stdscr.getmaxyx()
            attr = _cp(COLOR_HEADER) | curses.A_BOLD
            _fill_line(self.stdscr, 0, 0, w, attr)

            right_text = "  [?] Help  [Esc] Menu  "
            left_text = left_text[:w // 2]
            right_part = right_text[-min(len(right_text), w // 3):]
            available_center = w - len(left_text) - len(right_part)
            ct = center_text[:available_center].center(available_center)

            _safe_addstr(self.stdscr, 0, 0, left_text, attr)
            _safe_addstr(self.stdscr, 0, len(left_text), ct, attr)
            _safe_addstr(self.stdscr, 0, w - len(right_part) - 1, right_part, attr)
        except curses.error:
            pass

    def _draw_outer_box(self, h: int, w: int, story_w: int, editor_x: int) -> None:
        """Draw the outer decorative box and internal dividers."""
        try:
            border_attr = _cp(COLOR_DIALOG)

            # Row 1: top divider ├──────┬──────┤
            row1 = LT + HLINE * story_w + TT + HLINE * (w - story_w - 3) + RT
            _safe_addstr(self.stdscr, 1, 0, row1, border_attr)

            # Side borders and vertical divider for content rows (2..h-3)
            for row in range(2, h - 2):
                _safe_addstr(self.stdscr, row, 0, VLINE, border_attr)
                _safe_addstr(self.stdscr, row, story_w, VLINE, border_attr)
                _safe_addstr(self.stdscr, row, w - 1, VLINE, border_attr)

            # Row h-2: bottom separator ├──────┴──────┤
            row_sep = LT + HLINE * story_w + BT + HLINE * (w - story_w - 3) + RT
            _safe_addstr(self.stdscr, h - 2, 0, row_sep, border_attr)
        except curses.error:
            pass

    def _draw_story_panel(self, story_text: str, objectives: list,
                          hints: list, hint_index: int,
                          panel_w: int, top: int, rows: int) -> None:
        """Draw the left story / objectives / hints panel."""
        try:
            inner_w = max(1, panel_w - 2)  # leave space for left border and divider
            x_start = 1

            row = top

            # Story text
            story_lines = _wrap(story_text, inner_w)
            for line in story_lines:
                if row >= top + rows - 1:
                    break
                _safe_addstr(self.stdscr, row, x_start, line, _cp(COLOR_STORY))
                row += 1

            # Blank separator
            if row < top + rows - 1:
                row += 1

            # Objectives section
            if objectives and row < top + rows - 2:
                obj_header = "─── Objectives " + HLINE * max(0, inner_w - 16)
                _safe_addstr(self.stdscr, row, x_start,
                             obj_header[:inner_w], _cp(COLOR_MUTED) | curses.A_BOLD)
                row += 1
                for obj_text, done in objectives:
                    if row >= top + rows - 1:
                        break
                    if done:
                        marker = "\u2713"   # ✓
                        attr = _cp(COLOR_OBJECTIVE_DONE) | curses.A_BOLD
                    else:
                        marker = "\u25a1"   # □
                        attr = _cp(COLOR_OBJECTIVE_TODO)
                    label = f" {marker} {obj_text}"
                    _safe_addstr(self.stdscr, row, x_start,
                                 label[:inner_w], attr)
                    row += 1
                row += 1

            # Hints section
            if hints and row < top + rows - 2:
                hint_header = "─── Hints " + HLINE * max(0, inner_w - 11)
                _safe_addstr(self.stdscr, row, x_start,
                             hint_header[:inner_w], _cp(COLOR_MUTED) | curses.A_BOLD)
                row += 1
                safe_idx = hint_index % len(hints) if hints else 0
                hint_text = hints[safe_idx] if hints else ""
                hint_prefix = "[!] "
                hint_lines = _wrap(hint_text, inner_w - len(hint_prefix))
                for i, hl in enumerate(hint_lines):
                    if row >= top + rows - 1:
                        break
                    if i == 0:
                        _safe_addstr(self.stdscr, row, x_start,
                                     hint_prefix, _cp(COLOR_HINT) | curses.A_BOLD)
                        _safe_addstr(self.stdscr, row, x_start + len(hint_prefix),
                                     hl, _cp(COLOR_HINT))
                    else:
                        _safe_addstr(self.stdscr, row, x_start + len(hint_prefix),
                                     hl, _cp(COLOR_HINT))
                    row += 1
        except curses.error:
            pass

    def _draw_editor_panel(self, lines: list, cursor: tuple, mode: str,
                           visual_range, cmd_buf: str,
                           x_start: int, panel_w: int,
                           top: int, rows: int,
                           challenge: dict) -> None:
        """Draw the vim editor area (line numbers + text + cursor + selection)."""
        try:
            if not lines:
                lines = [""]

            cur_row, cur_col = cursor if cursor else (0, 0)
            cur_row = max(0, min(cur_row, len(lines) - 1))
            cur_col = max(0, cur_col)

            # Parse visual range
            vis_start = vis_end = None
            in_visual = mode in (MODE_VISUAL, MODE_VISUAL_LINE, MODE_VISUAL_BLOCK)
            if in_visual and visual_range:
                try:
                    (r1, c1), (r2, c2) = visual_range
                    if (r1, c1) > (r2, c2):
                        (r1, c1), (r2, c2) = (r2, c2), (r1, c1)
                    vis_start = (r1, c1)
                    vis_end = (r2, c2)
                except (TypeError, ValueError):
                    pass

            # Check for target buffer in challenge
            target_lines = challenge.get('target_lines', None) if challenge else None
            show_target = target_lines is not None

            # Allocate rows: top half editor, optional separator + bottom half target
            if show_target:
                editor_rows = (rows - 2) // 2
                target_start_row = top + editor_rows + 2
                target_rows = rows - editor_rows - 2
            else:
                editor_rows = rows
                target_start_row = 0
                target_rows = 0

            LINE_NUM_W = 4   # "NNN " = 4 chars

            # Scrolling: ensure cursor row is visible
            scroll_top = getattr(self, '_editor_scroll', 0)
            if cur_row < scroll_top:
                scroll_top = cur_row
            elif cur_row >= scroll_top + editor_rows:
                scroll_top = cur_row - editor_rows + 1
            self._editor_scroll = scroll_top

            text_w = panel_w - LINE_NUM_W - 2   # -2 for borders

            # Draw editor lines
            for i in range(editor_rows):
                abs_row = scroll_top + i
                screen_row = top + i
                line_attr = _cp(COLOR_NORMAL)

                if abs_row < len(lines):
                    line_text = lines[abs_row]
                    line_num_str = f"{abs_row + 1:>3} "
                    _safe_addstr(self.stdscr, screen_row, x_start + 1,
                                 line_num_str, _cp(COLOR_LINE_NUM))

                    # Render characters with selection / cursor highlights
                    display_text = line_text + " "  # ensure cursor visible on empty lines
                    for c_idx in range(min(len(display_text), text_w)):
                        ch = display_text[c_idx]
                        abs_c = c_idx   # column in buffer

                        # Determine attribute for this cell
                        if abs_row == cur_row and abs_c == cur_col:
                            attr = _cp(COLOR_CURSOR) | curses.A_REVERSE
                        elif in_visual and vis_start and vis_end:
                            cell = (abs_row, abs_c)
                            if mode == MODE_VISUAL_LINE:
                                selected = vis_start[0] <= abs_row <= vis_end[0]
                            elif mode == MODE_VISUAL_BLOCK:
                                c_lo = min(vis_start[1], vis_end[1])
                                c_hi = max(vis_start[1], vis_end[1])
                                selected = (vis_start[0] <= abs_row <= vis_end[0]
                                            and c_lo <= abs_c <= c_hi)
                            else:
                                selected = vis_start <= cell <= vis_end
                            attr = _cp(COLOR_SELECTION) if selected else line_attr
                        else:
                            attr = line_attr

                        _safe_addstr(self.stdscr, screen_row,
                                     x_start + 1 + LINE_NUM_W + c_idx,
                                     ch, attr)
                else:
                    # Tilde lines (beyond buffer end)
                    _safe_addstr(self.stdscr, screen_row, x_start + 1, "~",
                                 _cp(COLOR_MUTED))

            # Target buffer (if present)
            if show_target and target_lines is not None:
                sep_row = top + editor_rows
                sep_label = " TARGET "
                sep_fill = HLINE * ((panel_w - len(sep_label) - 4) // 2)
                sep_line = f"{sep_fill}{sep_label}{sep_fill}"
                _safe_addstr(self.stdscr, sep_row, x_start + 1,
                             sep_line[:panel_w - 2], _cp(COLOR_TARGET) | curses.A_BOLD)

                for i in range(target_rows):
                    screen_row = target_start_row + i
                    if i < len(target_lines):
                        t_line = target_lines[i]
                        ln_str = f"{i + 1:>3} "
                        _safe_addstr(self.stdscr, screen_row, x_start + 1,
                                     ln_str, _cp(COLOR_LINE_NUM))
                        _safe_addstr(self.stdscr, screen_row,
                                     x_start + 1 + LINE_NUM_W,
                                     t_line[:text_w], _cp(COLOR_TARGET))
                    else:
                        _safe_addstr(self.stdscr, screen_row, x_start + 1, "~",
                                     _cp(COLOR_MUTED))
        except curses.error:
            pass

    def _draw_vim_status(self, mode: str, cursor: tuple, cmd_buf: str,
                         x_start: int, panel_w: int, row: int) -> None:
        """Draw the vim status line (mode indicator + position)."""
        try:
            cur_row, cur_col = cursor if cursor else (0, 0)

            mode_labels = {
                MODE_NORMAL:          ("-- NORMAL --", COLOR_STATUS_NORMAL),
                MODE_INSERT:          ("-- INSERT --", COLOR_STATUS_INSERT),
                MODE_VISUAL:          ("-- VISUAL --", COLOR_STATUS_VISUAL),
                MODE_VISUAL_LINE:     ("-- V-LINE --", COLOR_STATUS_VISUAL),
                MODE_VISUAL_BLOCK:    ("-- V-BLOCK --", COLOR_STATUS_VISUAL),
                MODE_COMMAND:         ("-- COMMAND --", COLOR_STATUS_NORMAL),
                MODE_OPERATOR_PENDING:("-- PENDING --", COLOR_STATUS_INSERT),
                MODE_REPLACE:         ("-- REPLACE --", COLOR_STATUS_INSERT),
            }
            label, color_id = mode_labels.get(mode, ("-- NORMAL --", COLOR_STATUS_NORMAL))
            mode_attr = _cp(color_id) | curses.A_BOLD

            pos_str = f"Ln {cur_row + 1}, Col {cur_col + 1}"

            status_w = panel_w - 2
            # Fill entire status bar with mode color
            _fill_line(self.stdscr, row, x_start + 1, status_w, mode_attr)

            if mode == MODE_COMMAND and cmd_buf:
                cmd_display = (":" + cmd_buf)[:status_w]
                _safe_addstr(self.stdscr, row, x_start + 1, cmd_display, mode_attr)
            else:
                _safe_addstr(self.stdscr, row, x_start + 1, label, mode_attr)

            # Right-align position
            pos_x = x_start + 1 + status_w - len(pos_str) - 1
            if pos_x > x_start + 1 + len(label):
                _safe_addstr(self.stdscr, row, pos_x, pos_str, mode_attr)
        except curses.error:
            pass

    def _draw_stats_bar(self, player, challenge: dict, row: int, w: int) -> None:
        """Draw the bottom stats bar (HP, XP, level, keys, par, stars, chapter)."""
        try:
            hp = max(0, min(100, getattr(player, 'hp', 100)))
            max_hp = getattr(player, 'max_hp', 100)
            xp = getattr(player, 'xp', 0)
            level = getattr(player, 'level', 1)
            keystrokes = getattr(player, 'current_keystrokes', 0)
            par = challenge.get('par', 0) if challenge else 0
            stars = getattr(player, 'session_stars', 0)
            chapter_num = challenge.get('chapter', 1) if challenge else 1
            total_chapters = challenge.get('total_chapters', 20) if challenge else 20

            # HP bar
            filled = round(hp / 100 * BAR_SEGMENTS)
            hp_bar = BLOCK_FULL * filled + BLOCK_EMPTY * (BAR_SEGMENTS - filled)

            star_str = STAR_FULL * min(3, stars) + STAR_EMPTY * max(0, 3 - stars)

            # Build stats string with segments
            # We'll write it piece by piece to use different colors
            _fill_line(self.stdscr, row, 0, w, _cp(COLOR_NORMAL))

            x = 2
            # HP label
            _safe_addstr(self.stdscr, row, x, "HP: ", _cp(COLOR_NORMAL) | curses.A_BOLD)
            x += 4
            _safe_addstr(self.stdscr, row, x, hp_bar, _cp(COLOR_HP) | curses.A_BOLD)
            x += len(hp_bar) + 2

            # XP
            xp_str = f"XP: {xp:,}"
            _safe_addstr(self.stdscr, row, x, xp_str, _cp(COLOR_XP) | curses.A_BOLD)
            x += len(xp_str) + 2

            # Level
            lv_str = f"Lv: {level}"
            _safe_addstr(self.stdscr, row, x, lv_str, _cp(COLOR_NORMAL) | curses.A_BOLD)
            x += len(lv_str) + 2

            # Keys
            key_str = f"Keys: {keystrokes}"
            _safe_addstr(self.stdscr, row, x, key_str, _cp(COLOR_NORMAL))
            x += len(key_str) + 2

            # Par
            par_color = _cp(COLOR_SUCCESS) if par and keystrokes <= par else _cp(COLOR_NORMAL)
            par_str = f"Par: {par}"
            _safe_addstr(self.stdscr, row, x, par_str, par_color)
            x += len(par_str) + 2

            # Stars
            _safe_addstr(self.stdscr, row, x, star_str, _cp(COLOR_STAR) | curses.A_BOLD)
            x += len(star_str) + 2

            # Chapter progress
            ch_str = f"Chapter {chapter_num}/{total_chapters}"
            _safe_addstr(self.stdscr, row, x, ch_str, _cp(COLOR_MUTED))
        except curses.error:
            pass

    def _draw_centered_box(self, y: int, x: int, h: int, w: int,
                           title: str = "", title_attr: int = 0) -> None:
        """Draw a box with optional title; semi-transparent background."""
        try:
            border_attr = _cp(COLOR_DIALOG) | curses.A_BOLD
            # Top border
            _safe_addstr(self.stdscr, y, x,
                         TL + HLINE * (w - 2) + TR, border_attr)
            # Side borders
            for row in range(y + 1, y + h - 1):
                _safe_addstr(self.stdscr, row, x, VLINE, border_attr)
                _fill_line(self.stdscr, row, x + 1, w - 2)
                _safe_addstr(self.stdscr, row, x + w - 1, VLINE, border_attr)
            # Bottom border
            _safe_addstr(self.stdscr, y + h - 1, x,
                         BL + HLINE * (w - 2) + BR, border_attr)
            # Title
            if title:
                title_x = x + max(1, (w - len(title)) // 2)
                _safe_addstr(self.stdscr, y, title_x, title,
                             title_attr or border_attr)
        except curses.error:
            pass

    def _draw_flash_overlay(self, message: str, h: int, w: int) -> None:
        """Draw a large centred flash message."""
        try:
            box_w = min(len(message) + 8, w - 4)
            box_h = 5
            box_y = (h - box_h) // 2
            box_x = (w - box_w) // 2
            self._draw_centered_box(box_y, box_x, box_h, box_w)
            _center_text(self.stdscr, box_y + 2, message,
                         _cp(self._flash_color) | curses.A_BOLD)
        except curses.error:
            pass
