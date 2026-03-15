"""
VimQuest Game Loop — main state machine tying engine, UI, and levels together.
"""
import curses
import time
from engine import VimEngine
from ui import GameUI
from player import Player
from save import save_game, load_game, delete_save, save_exists
from challenges import check_challenge, get_hint, compute_stars
from levels import ALL_CHAPTERS, get_chapter
from story import CHAPTER_STORIES, MOTION_HINTS, TITLE_ART, VICTORY_ART, GAME_OVER_ART
from config import (MODE_NORMAL, MODE_INSERT, MODE_VISUAL, MODE_VISUAL_LINE,
                    MODE_VISUAL_BLOCK, KEY_ESC)

# Game states
STATE_TITLE = "title"
STATE_NAME_ENTRY = "name_entry"
STATE_CHAPTER_SELECT = "chapter_select"
STATE_STORY_INTRO = "story_intro"
STATE_CHALLENGE = "challenge"
STATE_CHALLENGE_COMPLETE = "challenge_complete"
STATE_CHAPTER_COMPLETE = "chapter_complete"
STATE_STORY_OUTRO = "story_outro"
STATE_PAUSE = "pause"
STATE_HELP = "help"
STATE_GAME_OVER = "game_over"
STATE_VICTORY = "victory"
STATE_QUIT = "quit"


class Game:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.ui = GameUI(stdscr)
        self.player = None
        self.state = STATE_TITLE
        self.current_chapter_num = 1
        self.current_challenge_idx = 0
        self.engine = None
        self.attempts = 0
        self.hint_index = 0
        self.flash_msg = ""
        self.flash_timer = 0
        self.status_msg = ""
        self.last_result = None
        self.title_selected = 0
        self.chapter_select_idx = 0
        self.pause_selected = 0
        self._name_buffer = ""
        self._story_page = 0

        # Setup curses
        curses.curs_set(0)
        stdscr.nodelay(False)
        stdscr.keypad(True)
        curses.set_escdelay(25)

        from config import init_colors
        init_colors()

    def run(self):
        """Main game loop."""
        while self.state != STATE_QUIT:
            try:
                self._tick()
            except KeyboardInterrupt:
                break
            except curses.error:
                # Terminal resize or other curses error - just redraw
                self.stdscr.clear()

    def _tick(self):
        """Process one frame/input cycle based on current state."""
        if self.state == STATE_TITLE:
            self._handle_title()
        elif self.state == STATE_NAME_ENTRY:
            self._handle_name_entry()
        elif self.state == STATE_CHAPTER_SELECT:
            self._handle_chapter_select()
        elif self.state == STATE_STORY_INTRO:
            self._handle_story_screen()
        elif self.state == STATE_CHALLENGE:
            self._handle_challenge()
        elif self.state == STATE_CHALLENGE_COMPLETE:
            self._handle_challenge_complete()
        elif self.state == STATE_CHAPTER_COMPLETE:
            self._handle_chapter_complete()
        elif self.state == STATE_STORY_OUTRO:
            self._handle_story_screen(outro=True)
        elif self.state == STATE_PAUSE:
            self._handle_pause()
        elif self.state == STATE_HELP:
            self._handle_help()
        elif self.state == STATE_GAME_OVER:
            self._handle_game_over()
        elif self.state == STATE_VICTORY:
            self._handle_victory()

    # ── Title Screen ──────────────────────────────────────────────────────────

    def _handle_title(self):
        options = ["New Game", "Continue", "Chapter Select", "Quit"]
        # Disable Continue if no save
        if not save_exists():
            options = ["New Game", "Chapter Select", "Quit"]

        self.ui.draw_title_screen(TITLE_ART, options, self.title_selected)
        key = self.stdscr.getch()

        n = len(options)
        if key in (curses.KEY_UP, ord('k')):
            self.title_selected = (self.title_selected - 1) % n
        elif key in (curses.KEY_DOWN, ord('j')):
            self.title_selected = (self.title_selected + 1) % n
        elif key in (ord('\n'), ord('\r'), ord(' ')):
            choice = options[self.title_selected]
            if choice == "New Game":
                delete_save()
                self._name_buffer = ""
                self.state = STATE_NAME_ENTRY
            elif choice == "Continue":
                p = load_game()
                if p:
                    self.player = p
                    self.current_chapter_num = p.current_chapter
                    self.state = STATE_CHAPTER_SELECT
            elif choice == "Chapter Select":
                p = load_game()
                if p:
                    self.player = p
                else:
                    self.player = Player(name="Cursor")
                self.state = STATE_CHAPTER_SELECT
            elif choice == "Quit":
                self.state = STATE_QUIT
        elif key == ord('q'):
            self.state = STATE_QUIT

    # ── Name Entry ────────────────────────────────────────────────────────────

    def _handle_name_entry(self):
        self.ui.draw_name_entry(self._name_buffer, "Enter your name, brave Mage:")
        key = self.stdscr.getch()

        if key in (ord('\n'), ord('\r')):
            name = self._name_buffer.strip() or "Cursor"
            self.player = Player(name=name)
            self.current_chapter_num = 1
            self.current_challenge_idx = 0
            save_game(self.player)
            self.state = STATE_STORY_INTRO
            self._story_page = 0
        elif key in (curses.KEY_BACKSPACE, 127, 8):
            self._name_buffer = self._name_buffer[:-1]
        elif key == KEY_ESC:
            self.state = STATE_TITLE
        elif 32 <= key <= 126 and len(self._name_buffer) < 20:
            self._name_buffer += chr(key)

    # ── Chapter Select ────────────────────────────────────────────────────────

    def _handle_chapter_select(self):
        chapters = ALL_CHAPTERS
        self.ui.draw_chapter_select(chapters, self.player, self.chapter_select_idx)
        key = self.stdscr.getch()

        n = len(chapters)
        if key in (curses.KEY_UP, ord('k')):
            self.chapter_select_idx = (self.chapter_select_idx - 1) % n
        elif key in (curses.KEY_DOWN, ord('j')):
            self.chapter_select_idx = (self.chapter_select_idx + 1) % n
        elif key in (ord('\n'), ord('\r'), ord(' ')):
            ch_num = self.chapter_select_idx + 1
            # Only allow access if unlocked
            if ch_num <= self.player.current_chapter:
                self.current_chapter_num = ch_num
                self.current_challenge_idx = 0
                self.state = STATE_STORY_INTRO
                self._story_page = 0
        elif key == KEY_ESC:
            self.state = STATE_TITLE

    # ── Story Screen ──────────────────────────────────────────────────────────

    def _handle_story_screen(self, outro=False):
        ch = get_chapter(self.current_chapter_num)
        story_data = CHAPTER_STORIES.get(self.current_chapter_num, {})
        if outro:
            text = story_data.get("outro", ch.get("story_outro", ""))
            art = ""
        else:
            text = story_data.get("intro", ch.get("story_intro", ""))
            art_dict = story_data.get("art", {})
            art = art_dict if isinstance(art_dict, str) else ""

        self.ui.draw_story_screen(text, art, continue_prompt=True)
        key = self.stdscr.getch()

        if key in (ord('\n'), ord('\r'), ord(' '), KEY_ESC):
            if outro:
                # Done with chapter
                if self.current_chapter_num >= len(ALL_CHAPTERS):
                    self.state = STATE_VICTORY
                else:
                    self.state = STATE_CHAPTER_SELECT
            else:
                # Start challenges
                self._start_challenge()
                self.state = STATE_CHALLENGE

    # ── Challenge ─────────────────────────────────────────────────────────────

    def _start_challenge(self):
        ch = get_chapter(self.current_chapter_num)
        challenges = ch.get("challenges", [])
        if self.current_challenge_idx >= len(challenges):
            return
        challenge = challenges[self.current_challenge_idx]

        self.engine = VimEngine(
            initial_text=challenge["initial_text"],
            allowed_motions=self.player.unlocked_motions,
        )
        self.engine.set_cursor(*challenge["initial_cursor"])
        self.engine.reset_keystroke_count()
        self.attempts = 0
        self.hint_index = 0
        self.flash_msg = ""
        self.flash_timer = 0
        self.status_msg = ""

    def _handle_challenge(self):
        ch = get_chapter(self.current_chapter_num)
        challenges = ch.get("challenges", [])

        if self.current_challenge_idx >= len(challenges):
            # All challenges done
            self._complete_chapter()
            return

        challenge = challenges[self.current_challenge_idx]
        story_data = CHAPTER_STORIES.get(self.current_chapter_num, {})

        # Story text for current challenge
        challenge_intros = story_data.get("challenge_intros", [])
        if self.current_challenge_idx < len(challenge_intros):
            story_text = challenge_intros[self.current_challenge_idx]
        else:
            story_text = challenge.get("story", "")

        # Build objectives list: completed = True for done challenges, current = partial
        objectives = []
        for i, c in enumerate(challenges):
            if i < self.current_challenge_idx:
                objectives.append((c["instruction"], True))
            elif i == self.current_challenge_idx:
                objectives.append((c["instruction"], False))
            else:
                objectives.append((c["instruction"], None))  # None = not yet reached

        # Hints
        hints = challenge.get("hints", [])

        # Decrement flash timer
        if self.flash_timer > 0:
            self.flash_timer -= 1
            if self.flash_timer == 0:
                self.flash_msg = ""

        # Draw
        self.ui.draw_game(
            engine=self.engine,
            challenge=challenge,
            player=self.player,
            story_text=story_text,
            objectives=objectives,
            hints=hints,
            hint_index=self.hint_index,
            message=self.status_msg,
            flash=self.flash_msg,
        )

        # Get input
        self.stdscr.nodelay(False)
        key = self.stdscr.getch()

        # Global shortcuts
        if key == ord('?'):
            self.state = STATE_HELP
            return
        if key == KEY_ESC and self.engine.get_mode() == MODE_NORMAL:
            self.state = STATE_PAUSE
            return

        # Feed key to vim engine
        result = self.engine.process_key(key)

        if result.get("action") == "quit":
            self.state = STATE_PAUSE
            return

        # Update status message
        if result.get("message"):
            self.status_msg = result["message"]

        # Check for hint request (pressing h when stuck — only show hint if in normal mode)
        # Hints are automatically revealed based on attempts

        # Check victory condition after every edit/move
        check_result = check_challenge(self.engine, challenge)
        if check_result.passed:
            # Challenge complete!
            keystrokes = self.engine.get_keystroke_count()
            par = challenge.get("par", 10)
            reward = self.player.complete_challenge(challenge["id"], keystrokes, par)
            self.last_result = reward
            save_game(self.player)
            self.state = STATE_CHALLENGE_COMPLETE
            self.flash_msg = "SUCCESS!"
            self.flash_timer = 60
        else:
            # Update hint based on attempts (approximate by keystroke count)
            ks = self.engine.get_keystroke_count()
            if ks > 0 and hints:
                new_hint_idx = min(ks // 8, len(hints) - 1)
                if new_hint_idx > self.hint_index:
                    self.hint_index = new_hint_idx

    # ── Challenge Complete ────────────────────────────────────────────────────

    def _handle_challenge_complete(self):
        if self.last_result is None:
            self._advance_challenge()
            return

        self.ui.draw_challenge_complete(
            stars=self.last_result["stars"],
            xp_earned=self.last_result["xp_earned"],
            keystrokes=self.last_result["keystrokes"],
            par=self.last_result["par"],
        )
        key = self.stdscr.getch()
        if key in (ord('\n'), ord('\r'), ord(' '), KEY_ESC, ord('n')):
            self.last_result = None
            self._advance_challenge()

    def _advance_challenge(self):
        ch = get_chapter(self.current_chapter_num)
        challenges = ch.get("challenges", [])
        self.current_challenge_idx += 1

        if self.current_challenge_idx >= len(challenges):
            self._complete_chapter()
        else:
            self._start_challenge()
            self.state = STATE_CHALLENGE

    def _complete_chapter(self):
        ch = get_chapter(self.current_chapter_num)
        motions = ch.get("motions_taught", [])
        self.player.complete_chapter(self.current_chapter_num, motions)
        save_game(self.player)
        self.state = STATE_CHAPTER_COMPLETE

    # ── Chapter Complete ──────────────────────────────────────────────────────

    def _handle_chapter_complete(self):
        ch = get_chapter(self.current_chapter_num)
        total_stars = self.player.get_chapter_stars(self.current_chapter_num, ch)
        max_stars = len(ch.get("challenges", [])) * 3

        self.ui.draw_chapter_complete(
            chapter_num=self.current_chapter_num,
            title=ch.get("title", ""),
            story_outro=ch.get("lesson_summary", ""),
            stars_total=total_stars,
        )
        key = self.stdscr.getch()
        if key in (ord('\n'), ord('\r'), ord(' '), KEY_ESC):
            self.current_challenge_idx = 0
            self.state = STATE_STORY_OUTRO
            self._story_page = 0

    # ── Pause Menu ────────────────────────────────────────────────────────────

    def _handle_pause(self):
        options = ["Resume", "Chapter Select", "Save & Quit"]
        self.ui.draw_pause_menu(options, self.pause_selected)
        key = self.stdscr.getch()

        n = len(options)
        if key in (curses.KEY_UP, ord('k')):
            self.pause_selected = (self.pause_selected - 1) % n
        elif key in (curses.KEY_DOWN, ord('j')):
            self.pause_selected = (self.pause_selected + 1) % n
        elif key in (ord('\n'), ord('\r'), ord(' ')):
            choice = options[self.pause_selected]
            if choice == "Resume":
                self.state = STATE_CHALLENGE
                self.pause_selected = 0
            elif choice == "Chapter Select":
                self.state = STATE_CHAPTER_SELECT
                self.pause_selected = 0
            elif choice == "Save & Quit":
                if self.player:
                    save_game(self.player)
                self.state = STATE_QUIT
        elif key == KEY_ESC:
            self.state = STATE_CHALLENGE
            self.pause_selected = 0

    # ── Help Overlay ──────────────────────────────────────────────────────────

    def _handle_help(self):
        ch = get_chapter(self.current_chapter_num)
        motions_taught = ch.get("motions_taught", [])
        # Build list of (motion, description) pairs
        motions = []
        for m in self.player.unlocked_motions:
            desc = MOTION_HINTS.get(m, "")
            if desc:
                motions.append((m, desc))

        self.ui.draw_help_overlay(motions)
        key = self.stdscr.getch()
        if key in (ord('?'), KEY_ESC, ord('q'), ord('\n'), ord('\r')):
            self.state = STATE_CHALLENGE

    # ── Game Over ─────────────────────────────────────────────────────────────

    def _handle_game_over(self):
        self.ui.draw_game_over(GAME_OVER_ART)
        key = self.stdscr.getch()
        if key in (ord('\n'), ord('\r'), ord(' '), KEY_ESC):
            self.state = STATE_TITLE

    # ── Victory ───────────────────────────────────────────────────────────────

    def _handle_victory(self):
        stats = {
            "xp": self.player.xp,
            "level": self.player.get_level(),
            "keystrokes": self.player.total_keystrokes,
            "challenges": self.player.total_challenges,
            "perfect": self.player.challenges_perfect,
        }
        self.ui.draw_victory(VICTORY_ART, stats)
        key = self.stdscr.getch()
        if key in (ord('\n'), ord('\r'), ord(' '), KEY_ESC, ord('q')):
            self.state = STATE_TITLE
