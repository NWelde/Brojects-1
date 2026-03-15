"""
VimQuest VimEngine — a simplified vim motion/edit simulator.

Supports the motions taught across all 20 chapters:
  hjkl, word motions, line motions, find-char, search,
  insert entry points, delete/change/yank operators,
  counts, visual mode, text objects, marks, registers,
  macros, replace, undo/redo, window splits (stub), ex commands.
"""
import curses
import re
from config import (
    MODE_NORMAL, MODE_INSERT, MODE_VISUAL, MODE_VISUAL_LINE,
    MODE_VISUAL_BLOCK, MODE_COMMAND, MODE_OPERATOR_PENDING, MODE_REPLACE,
    KEY_ESC, KEY_CTRL_R, KEY_CTRL_D, KEY_CTRL_U, KEY_CTRL_V,
    KEY_CTRL_W, KEY_CTRL_F, KEY_CTRL_B,
)


class VimEngine:
    """Simplified vim engine that drives the VimQuest challenge system."""

    def __init__(self, initial_text: str, allowed_motions=None):
        self._lines = initial_text.split("\n")
        self._allowed_motions = set(allowed_motions) if allowed_motions else None
        self._row = 0
        self._col = 0
        self._mode = MODE_NORMAL
        self._keystroke_count = 0
        self._used_motions = []   # list of motion strings used
        self._command_buf = ""    # for : commands
        self._pending_op = ""     # d, c, y, >, <
        self._count_buf = ""      # numeric prefix
        self._visual_start = None # (row, col)
        self._visual_mode = MODE_VISUAL
        # Registers (named + unnamed)
        self._registers = {"\"": "", "_": ""}
        self._active_register = "\""
        # Marks
        self._marks = {}
        # Macros
        self._macro_recording = None   # letter being recorded
        self._macros = {}
        self._macro_keys = []          # keys recorded so far
        self._macro_playing = False
        # Undo history: list of (lines, row, col)
        self._undo_stack = []
        self._redo_stack = []
        # Search
        self._last_search = ""
        self._search_forward = True
        self._search_buf = ""
        self._in_search = False
        self._search_dir_forward = True
        # Find-char
        self._last_find_char = ""
        self._last_find_cmd = "f"
        # Insert buffer (for undo)
        self._insert_changes = False

    # ── Public API ────────────────────────────────────────────────────────────

    def set_cursor(self, row: int, col: int):
        self._row = max(0, min(row, len(self._lines) - 1))
        self._col = max(0, min(col, max(0, len(self._lines[self._row]) - 1)))

    def reset_keystroke_count(self):
        self._keystroke_count = 0
        self._used_motions.clear()

    def get_cursor(self):
        return (self._row, self._col)

    def get_mode(self) -> str:
        return self._mode

    def get_text(self) -> str:
        return "\n".join(self._lines)

    def get_lines(self):
        return list(self._lines)

    def get_keystroke_count(self) -> int:
        return self._keystroke_count

    def get_used_motions(self):
        return list(self._used_motions)

    def get_visual_range(self):
        if self._mode not in (MODE_VISUAL, MODE_VISUAL_LINE, MODE_VISUAL_BLOCK):
            return None
        if self._visual_start is None:
            return None
        sr, sc = self._visual_start
        er, ec = self._row, self._col
        if (sr, sc) <= (er, ec):
            return ((sr, sc), (er, ec))
        return ((er, ec), (sr, sc))

    def get_command_buffer(self) -> str:
        if self._in_search:
            prefix = "/" if self._search_dir_forward else "?"
            return prefix + self._search_buf
        return self._command_buf

    # ── Key Processing ────────────────────────────────────────────────────────

    def process_key(self, key: int) -> dict:
        """Process a single key press. Returns dict with 'action' and 'message'."""
        self._keystroke_count += 1
        result = {"action": None, "message": ""}

        if self._in_search:
            return self._handle_search_input(key)

        if self._mode == MODE_INSERT:
            return self._handle_insert(key)

        if self._mode == MODE_REPLACE:
            return self._handle_replace(key)

        if self._mode == MODE_COMMAND:
            return self._handle_command_input(key)

        if self._mode in (MODE_VISUAL, MODE_VISUAL_LINE, MODE_VISUAL_BLOCK):
            return self._handle_visual(key)

        # Normal mode
        return self._handle_normal(key)

    # ── Normal Mode ───────────────────────────────────────────────────────────

    def _handle_normal(self, key: int) -> dict:
        result = {"action": None, "message": ""}

        ch = chr(key) if 32 <= key <= 126 else ""

        # Count accumulation
        if ch.isdigit() and (ch != "0" or self._count_buf):
            self._count_buf += ch
            return result

        count = int(self._count_buf) if self._count_buf else 1
        self._count_buf = ""

        # Register prefix
        if ch == '"' and not self._pending_op:
            # next char is register name — handled via _count_buf trick
            # We'll capture it on next keypress by flagging
            self._active_register = '"'
            self._command_buf = '"'
            return result

        # Operator-pending: d, c, y, >, <
        if self._pending_op:
            return self._handle_operator_pending(key, count)

        # Quit (pass-through for pause)
        if key == KEY_ESC:
            self._pending_op = ""
            self._count_buf = ""
            self._command_buf = ""
            self._active_register = '"'
            result["action"] = "esc"
            return result

        if ch == "q" and not self._macro_recording:
            # Start recording — next char is register
            self._command_buf = "q"
            return result

        if self._command_buf == "q":
            self._command_buf = ""
            if ch.isalpha():
                self._macro_recording = ch
                self._macro_keys = []
                self._used_motions.append(f"q{ch}")
            return result

        if ch == "@" and not self._macro_playing:
            self._command_buf = "@"
            return result

        if self._command_buf == "@":
            self._command_buf = ""
            if ch.isalpha() or ch == "@":
                reg = self._macro_recording if ch == "@" else ch
                macro = self._macros.get(reg, "")
                self._used_motions.append(f"@{ch}")
                return self._play_macro(macro, count)
            return result

        # g-prefix commands
        if ch == "g":
            self._command_buf = "g"
            return result

        if self._command_buf == "g":
            self._command_buf = ""
            return self._handle_g_motion(ch, count)

        # Z-prefix
        if ch == "Z":
            self._command_buf = "Z"
            return result

        if self._command_buf == "Z":
            self._command_buf = ""
            if ch == "Z":
                result["action"] = "quit"
            return result

        # Ctrl-W prefix
        if key == KEY_CTRL_W:
            self._command_buf = "^W"
            return result

        if self._command_buf == "^W":
            self._command_buf = ""
            self._used_motions.append(f"Ctrl-w {ch}")
            result["message"] = f"Window command Ctrl-w {ch} (not simulated)"
            return result

        # Find char
        if ch in "fFtT":
            self._command_buf = ch
            return result

        if self._command_buf and self._command_buf in "fFtT":
            cmd = self._command_buf
            self._command_buf = ""
            if ch:
                self._do_find_char(cmd, ch, count)
                self._used_motions.append(f"{cmd}{ch}")
            return result

        # Mark set/jump
        if ch == "m":
            self._command_buf = "m"
            return result

        if self._command_buf == "m":
            self._command_buf = ""
            if ch.isalpha():
                self._marks[ch] = (self._row, self._col)
                self._used_motions.append(f"m{ch}")
            return result

        if ch == "'":
            self._command_buf = "'"
            return result

        if self._command_buf == "'":
            self._command_buf = ""
            if ch == "'":
                # jump back
                self._used_motions.append("''")
            elif ch.isalpha() and ch in self._marks:
                mr, mc = self._marks[ch]
                self._row = mr
                self._col = 0
                self._clamp()
                self._used_motions.append(f"'{ch}")
            return result

        if ch == "`":
            self._command_buf = "`"
            return result

        if self._command_buf == "`":
            self._command_buf = ""
            if ch == "`":
                self._used_motions.append("``")
            elif ch.isalpha() and ch in self._marks:
                mr, mc = self._marks[ch]
                self._row = mr
                self._col = mc
                self._clamp()
                self._used_motions.append(f"`{ch}")
            return result

        # Register selection prefix for operator
        if ch == '"':
            self._command_buf = '"'
            return result

        if self._command_buf == '"':
            self._command_buf = ""
            if ch.isalpha() or ch in "0123456789_+*":
                self._active_register = ch
            return result

        # === Single-key normal mode commands ===

        # Movement
        if ch == "h" or key == curses.KEY_LEFT:
            for _ in range(count):
                self._move_left()
            self._used_motions.append("h")
        elif ch == "l" or key == curses.KEY_RIGHT:
            for _ in range(count):
                self._move_right()
            self._used_motions.append("l")
        elif ch == "j" or key == curses.KEY_DOWN:
            for _ in range(count):
                self._move_down()
            self._used_motions.append("j")
        elif ch == "k" or key == curses.KEY_UP:
            for _ in range(count):
                self._move_up()
            self._used_motions.append("k")

        # Word motions
        elif ch == "w":
            for _ in range(count):
                self._word_forward(big=False)
            self._used_motions.append("w")
        elif ch == "W":
            for _ in range(count):
                self._word_forward(big=True)
            self._used_motions.append("W")
        elif ch == "b":
            for _ in range(count):
                self._word_backward(big=False)
            self._used_motions.append("b")
        elif ch == "B":
            for _ in range(count):
                self._word_backward(big=True)
            self._used_motions.append("B")
        elif ch == "e":
            for _ in range(count):
                self._word_end(big=False)
            self._used_motions.append("e")
        elif ch == "E":
            for _ in range(count):
                self._word_end(big=True)
            self._used_motions.append("E")

        # Line motions
        elif ch == "0":
            self._col = 0
            self._used_motions.append("0")
        elif ch == "^":
            self._col = self._first_non_blank()
            self._used_motions.append("^")
        elif ch == "$":
            line = self._lines[self._row]
            self._col = max(0, len(line) - 1)
            self._used_motions.append("$")
        elif ch == "G":
            self._row = min(count - 1, len(self._lines) - 1) if self._count_buf == "" and count == 1 else min(count - 1, len(self._lines) - 1)
            if count == 1 and self._count_buf == "":
                self._row = len(self._lines) - 1
            else:
                self._row = min(count - 1, len(self._lines) - 1)
            self._clamp_col()
            self._used_motions.append("G")
        elif ch == "H":
            self._row = 0
            self._clamp_col()
        elif ch == "L":
            self._row = len(self._lines) - 1
            self._clamp_col()
        elif ch == "M":
            self._row = len(self._lines) // 2
            self._clamp_col()

        # Search
        elif ch == "/":
            self._in_search = True
            self._search_dir_forward = True
            self._search_buf = ""
        elif ch == "?":
            self._in_search = True
            self._search_dir_forward = False
            self._search_buf = ""
        elif ch == "n":
            self._search_next(forward=self._search_forward)
            self._used_motions.append("n")
        elif ch == "N":
            self._search_next(forward=not self._search_forward)
            self._used_motions.append("N")
        elif ch == "*":
            word = self._word_under_cursor()
            if word:
                self._last_search = re.escape(word)
                self._search_forward = True
                self._search_next(forward=True)
            self._used_motions.append("*")
        elif ch == "#":
            word = self._word_under_cursor()
            if word:
                self._last_search = re.escape(word)
                self._search_forward = False
                self._search_next(forward=False)
            self._used_motions.append("#")

        # Operators: enter pending mode
        elif ch == "d":
            self._pending_op = "d"
            self._used_motions.append("d")
            return result
        elif ch == "c":
            self._pending_op = "c"
            self._used_motions.append("c")
            return result
        elif ch == "y":
            self._pending_op = "y"
            self._used_motions.append("y")
            return result
        elif ch == ">":
            self._pending_op = ">"
            return result
        elif ch == "<":
            self._pending_op = "<"
            return result

        # Quick single-char delete/change
        elif ch == "x":
            self._save_undo()
            line = self._lines[self._row]
            if self._col < len(line):
                deleted = line[self._col:self._col + count]
                self._registers['"'] = deleted
                self._lines[self._row] = line[:self._col] + line[self._col + count:]
                self._clamp_col()
            self._used_motions.append("x")
        elif ch == "X":
            self._save_undo()
            line = self._lines[self._row]
            start = max(0, self._col - count)
            deleted = line[start:self._col]
            self._registers['"'] = deleted
            self._lines[self._row] = line[:start] + line[self._col:]
            self._col = start
            self._clamp_col()
            self._used_motions.append("X")
        elif ch == "D":
            self._save_undo()
            line = self._lines[self._row]
            self._registers['"'] = line[self._col:]
            self._lines[self._row] = line[:self._col]
            self._clamp_col()
            self._used_motions.append("D")
        elif ch == "C":
            self._save_undo()
            line = self._lines[self._row]
            self._registers['"'] = line[self._col:]
            self._lines[self._row] = line[:self._col]
            self._clamp_col()
            self._mode = MODE_INSERT
            self._used_motions.append("C")
        elif ch == "s":
            self._save_undo()
            line = self._lines[self._row]
            deleted = line[self._col:self._col + count]
            self._registers['"'] = deleted
            self._lines[self._row] = line[:self._col] + line[self._col + count:]
            self._clamp_col()
            self._mode = MODE_INSERT
            self._used_motions.append("s")
        elif ch == "S":
            self._save_undo()
            self._registers['"'] = self._lines[self._row]
            self._lines[self._row] = ""
            self._col = 0
            self._mode = MODE_INSERT
            self._used_motions.append("S")

        # Yank/put
        elif ch == "p":
            self._save_undo()
            text = self._registers.get(self._active_register, "")
            if "\n" in text:
                # Linewise paste below
                idx = self._row + 1
                new_lines = text.rstrip("\n").split("\n")
                self._lines = self._lines[:idx] + new_lines + self._lines[idx:]
                self._row = idx
                self._col = self._first_non_blank()
            else:
                line = self._lines[self._row]
                pos = self._col + 1
                self._lines[self._row] = line[:pos] + text + line[pos:]
                self._col = pos + len(text) - 1
            self._active_register = '"'
            self._used_motions.append("p")
        elif ch == "P":
            self._save_undo()
            text = self._registers.get(self._active_register, "")
            if "\n" in text:
                idx = self._row
                new_lines = text.rstrip("\n").split("\n")
                self._lines = self._lines[:idx] + new_lines + self._lines[idx:]
                self._row = idx
                self._col = self._first_non_blank()
            else:
                line = self._lines[self._row]
                self._lines[self._row] = line[:self._col] + text + line[self._col:]
                self._col = self._col + len(text) - 1
            self._active_register = '"'
            self._used_motions.append("P")

        # Replace
        elif ch == "r":
            self._command_buf = "r"
            return result

        elif self._command_buf == "r":
            self._command_buf = ""
            if ch:
                self._save_undo()
                line = self._lines[self._row]
                if self._col < len(line):
                    self._lines[self._row] = line[:self._col] + ch + line[self._col + 1:]
                self._used_motions.append("r")
            return result

        elif ch == "R":
            self._mode = MODE_REPLACE
            self._used_motions.append("R")

        # Insert entry points
        elif ch == "i":
            self._save_undo()
            self._mode = MODE_INSERT
            self._used_motions.append("i")
        elif ch == "a":
            self._save_undo()
            line = self._lines[self._row]
            if self._col < len(line):
                self._col += 1
            self._mode = MODE_INSERT
            self._used_motions.append("a")
        elif ch == "I":
            self._save_undo()
            self._col = self._first_non_blank()
            self._mode = MODE_INSERT
            self._used_motions.append("I")
        elif ch == "A":
            self._save_undo()
            self._col = len(self._lines[self._row])
            self._mode = MODE_INSERT
            self._used_motions.append("A")
        elif ch == "o":
            self._save_undo()
            self._lines.insert(self._row + 1, "")
            self._row += 1
            self._col = 0
            self._mode = MODE_INSERT
            self._used_motions.append("o")
        elif ch == "O":
            self._save_undo()
            self._lines.insert(self._row, "")
            self._col = 0
            self._mode = MODE_INSERT
            self._used_motions.append("O")

        # Undo / Redo
        elif ch == "u":
            self._do_undo()
            self._used_motions.append("u")
        elif key == KEY_CTRL_R:
            self._do_redo()
            self._used_motions.append("Ctrl-r")

        # Visual mode
        elif ch == "v":
            if self._mode == MODE_VISUAL:
                self._mode = MODE_NORMAL
            else:
                self._mode = MODE_VISUAL
                self._visual_start = (self._row, self._col)
            self._used_motions.append("v")
        elif ch == "V":
            if self._mode == MODE_VISUAL_LINE:
                self._mode = MODE_NORMAL
            else:
                self._mode = MODE_VISUAL_LINE
                self._visual_start = (self._row, self._col)
            self._used_motions.append("V")
        elif key == KEY_CTRL_V:
            if self._mode == MODE_VISUAL_BLOCK:
                self._mode = MODE_NORMAL
            else:
                self._mode = MODE_VISUAL_BLOCK
                self._visual_start = (self._row, self._col)
            self._used_motions.append("Ctrl-V")

        # Command mode
        elif ch == ":":
            self._mode = MODE_COMMAND
            self._command_buf = ":"

        # Join lines
        elif ch == "J":
            self._save_undo()
            if self._row < len(self._lines) - 1:
                self._lines[self._row] = self._lines[self._row] + " " + self._lines[self._row + 1].lstrip()
                self._lines.pop(self._row + 1)

        # Tilde (toggle case)
        elif ch == "~":
            self._save_undo()
            line = self._lines[self._row]
            if self._col < len(line):
                c = line[self._col]
                toggled = c.upper() if c.islower() else c.lower()
                self._lines[self._row] = line[:self._col] + toggled + line[self._col + 1:]
                self._col = min(self._col + 1, len(self._lines[self._row]) - 1)

        # Scroll
        elif key == KEY_CTRL_D:
            self._row = min(self._row + 10, len(self._lines) - 1)
            self._clamp_col()
        elif key == KEY_CTRL_U:
            self._row = max(0, self._row - 10)
            self._clamp_col()
        elif key == KEY_CTRL_F:
            self._row = min(self._row + 20, len(self._lines) - 1)
            self._clamp_col()
        elif key == KEY_CTRL_B:
            self._row = max(0, self._row - 20)
            self._clamp_col()

        elif ch == ";":
            if self._last_find_char:
                self._do_find_char(self._last_find_cmd, self._last_find_char, count)
            self._used_motions.append(";")
        elif ch == ",":
            if self._last_find_char:
                # reverse find
                rev = {"f": "F", "F": "f", "t": "T", "T": "t"}
                self._do_find_char(rev.get(self._last_find_cmd, self._last_find_cmd),
                                   self._last_find_char, count)
            self._used_motions.append(",")

        elif ch == "." and not self._pending_op:
            # Repeat last action — simplified: just a marker
            result["message"] = ". (repeat)"

        return result

    # ── g-prefix motions ──────────────────────────────────────────────────────

    def _handle_g_motion(self, ch: str, count: int) -> dict:
        result = {"action": None, "message": ""}
        if ch == "g":
            self._row = 0
            self._col = self._first_non_blank()
            self._used_motions.append("gg")
        elif ch == "e":
            for _ in range(count):
                self._word_end_backward(big=False)
            self._used_motions.append("ge")
        elif ch == "E":
            for _ in range(count):
                self._word_end_backward(big=True)
            self._used_motions.append("gE")
        elif ch == "v":
            # re-select last visual
            self._mode = MODE_VISUAL
            self._visual_start = (self._row, self._col)
            self._used_motions.append("gv")
        elif ch == "0":
            self._col = 0
        elif ch == "^":
            self._col = self._first_non_blank()
        elif ch == "$":
            self._col = max(0, len(self._lines[self._row]) - 1)
        return result

    # ── Operator Pending ─────────────────────────────────────────────────────

    def _handle_operator_pending(self, key: int, count: int) -> dict:
        result = {"action": None, "message": ""}
        op = self._pending_op
        self._pending_op = ""
        ch = chr(key) if 32 <= key <= 126 else ""

        if key == KEY_ESC:
            self._count_buf = ""
            return result

        # dd, cc, yy (line-wise operator)
        if ch == op:
            self._save_undo()
            lines_to_op = []
            for i in range(count):
                idx = self._row
                if idx < len(self._lines):
                    lines_to_op.append(self._lines[idx])
                    if op in ("d", "c"):
                        self._lines.pop(idx)
                    elif op == "y":
                        pass
            if not self._lines:
                self._lines = [""]
            self._registers['"'] = "\n".join(lines_to_op) + "\n"
            self._clamp()
            if op == "c":
                self._lines.insert(self._row, "")
                self._col = 0
                self._mode = MODE_INSERT
            elif op == "d":
                if self._row >= len(self._lines):
                    self._row = len(self._lines) - 1
                self._clamp_col()
            suffix = op * 2
            if suffix not in self._used_motions[-1:]:
                self._used_motions.append(suffix)
            return result

        # Handle text objects: iw, aw, i", a", i(, a(, etc.
        if ch in "ia":
            self._command_buf = ch
            return self._handle_text_object_op(op, key, count)

        # Handle motion: apply operator to motion range
        # Temporarily execute motion to find range
        save_row, save_col = self._row, self._col
        motion_result = self._execute_motion_key(key, count)
        new_row, new_col = self._row, self._col
        self._row, self._col = save_row, save_col

        # Compute the range [start, end)
        if (save_row, save_col) <= (new_row, new_col):
            r1, c1 = save_row, save_col
            r2, c2 = new_row, new_col
        else:
            r1, c1 = new_row, new_col
            r2, c2 = save_row, save_col

        self._save_undo()
        text_deleted = self._extract_range(r1, c1, r2, c2)
        self._registers['"'] = text_deleted

        if op in ("d", "c"):
            self._delete_range(r1, c1, r2, c2)
            self._row, self._col = r1, c1
            self._clamp()
        elif op == "y":
            self._row, self._col = save_row, save_col

        if op in (">", "<"):
            # Indent/dedent lines in range
            shift = "    "
            for ri in range(r1, min(r2 + 1, len(self._lines))):
                if op == ">":
                    self._lines[ri] = shift + self._lines[ri]
                else:
                    if self._lines[ri].startswith(shift):
                        self._lines[ri] = self._lines[ri][len(shift):]
                    elif self._lines[ri].startswith("\t"):
                        self._lines[ri] = self._lines[ri][1:]
            self._row, self._col = save_row, save_col

        if op == "c":
            self._mode = MODE_INSERT

        return result

    def _handle_text_object_op(self, op: str, key: int, count: int) -> dict:
        """Handle i{obj}/a{obj} text object for operator."""
        result = {"action": None, "message": ""}
        # We need next key for the object type
        # We'll just store the op and wait — but since we can't get next key here,
        # we set a special pending state
        self._pending_op = op
        self._command_buf = chr(key) if 32 <= key <= 126 else ""
        return result

    # ── Visual Mode ───────────────────────────────────────────────────────────

    def _handle_visual(self, key: int) -> dict:
        result = {"action": None, "message": ""}
        ch = chr(key) if 32 <= key <= 126 else ""
        count = int(self._count_buf) if self._count_buf else 1
        self._count_buf = ""

        if key == KEY_ESC or ch == "v" or ch == "V":
            self._mode = MODE_NORMAL
            self._visual_start = None
            self._used_motions.append("v")
            return result

        # Visual operators
        if ch == "d" or key == curses.KEY_DC:
            self._save_undo()
            text = self._get_visual_text()
            self._registers['"'] = text
            self._delete_visual()
            self._mode = MODE_NORMAL
            self._visual_start = None
            self._used_motions.append("d (visual)")
            return result

        if ch == "y":
            text = self._get_visual_text()
            self._registers['"'] = text
            self._mode = MODE_NORMAL
            self._row, self._col = self._visual_start or (self._row, self._col)
            self._visual_start = None
            self._used_motions.append("y (visual)")
            return result

        if ch == "c":
            self._save_undo()
            self._registers['"'] = self._get_visual_text()
            self._delete_visual()
            self._mode = MODE_INSERT
            self._visual_start = None
            self._used_motions.append("c (visual)")
            return result

        if ch == ">":
            self._visual_indent(">")
            self._mode = MODE_NORMAL
            self._visual_start = None
            self._used_motions.append("> (visual)")
            return result

        if ch == "<":
            self._visual_indent("<")
            self._mode = MODE_NORMAL
            self._visual_start = None
            self._used_motions.append("< (visual)")
            return result

        if ch == "~":
            self._save_undo()
            self._visual_toggle_case()
            self._mode = MODE_NORMAL
            self._visual_start = None
            return result

        if ch == "u":
            self._save_undo()
            self._visual_to_lower()
            self._mode = MODE_NORMAL
            self._visual_start = None
            return result

        if ch == "U":
            self._save_undo()
            self._visual_to_upper()
            self._mode = MODE_NORMAL
            self._visual_start = None
            return result

        # Movement in visual mode — just move cursor
        self._execute_motion_key(key, count)
        return result

    # ── Insert Mode ───────────────────────────────────────────────────────────

    def _handle_insert(self, key: int) -> dict:
        result = {"action": None, "message": ""}

        if key == KEY_ESC:
            self._mode = MODE_NORMAL
            self._col = max(0, self._col - 1)
            self._clamp_col()
            self._used_motions.append("Esc")
            return result

        if key in (curses.KEY_BACKSPACE, 127, 8):
            line = self._lines[self._row]
            if self._col > 0:
                self._lines[self._row] = line[:self._col - 1] + line[self._col:]
                self._col -= 1
            elif self._row > 0:
                # Join with previous line
                prev = self._lines[self._row - 1]
                self._col = len(prev)
                self._lines[self._row - 1] = prev + line
                self._lines.pop(self._row)
                self._row -= 1
            return result

        if key in (ord('\n'), ord('\r')):
            line = self._lines[self._row]
            new_line = line[self._col:]
            self._lines[self._row] = line[:self._col]
            self._lines.insert(self._row + 1, new_line)
            self._row += 1
            self._col = 0
            return result

        if key == curses.KEY_LEFT:
            self._col = max(0, self._col - 1)
            return result
        if key == curses.KEY_RIGHT:
            self._col = min(len(self._lines[self._row]), self._col + 1)
            return result
        if key == curses.KEY_UP:
            self._move_up()
            return result
        if key == curses.KEY_DOWN:
            self._move_down()
            return result

        if 32 <= key <= 126:
            ch = chr(key)
            line = self._lines[self._row]
            self._lines[self._row] = line[:self._col] + ch + line[self._col:]
            self._col += 1

        return result

    # ── Replace Mode ─────────────────────────────────────────────────────────

    def _handle_replace(self, key: int) -> dict:
        result = {"action": None, "message": ""}

        if key == KEY_ESC:
            self._mode = MODE_NORMAL
            self._col = max(0, self._col - 1)
            return result

        if 32 <= key <= 126:
            ch = chr(key)
            line = self._lines[self._row]
            if self._col < len(line):
                self._lines[self._row] = line[:self._col] + ch + line[self._col + 1:]
            else:
                self._lines[self._row] = line + ch
            self._col += 1

        return result

    # ── Command Mode ──────────────────────────────────────────────────────────

    def _handle_command_input(self, key: int) -> dict:
        result = {"action": None, "message": ""}

        if key == KEY_ESC:
            self._mode = MODE_NORMAL
            self._command_buf = ""
            return result

        if key in (ord('\n'), ord('\r')):
            cmd = self._command_buf[1:].strip()  # strip leading :
            self._mode = MODE_NORMAL
            self._command_buf = ""
            return self._execute_ex_command(cmd)

        if key in (curses.KEY_BACKSPACE, 127, 8):
            if len(self._command_buf) > 1:
                self._command_buf = self._command_buf[:-1]
            else:
                self._mode = MODE_NORMAL
                self._command_buf = ""
            return result

        if 32 <= key <= 126:
            self._command_buf += chr(key)

        return result

    def _execute_ex_command(self, cmd: str) -> dict:
        result = {"action": None, "message": ""}
        self._used_motions.append(f":{cmd}")

        if cmd in ("q", "q!", "wq", "x"):
            result["action"] = "quit"
            return result

        if cmd == "w":
            result["message"] = "[saved]"
            return result

        # Goto line: :N
        if cmd.isdigit():
            n = int(cmd) - 1
            self._row = max(0, min(n, len(self._lines) - 1))
            self._col = self._first_non_blank()
            self._used_motions.append(":[n]")
            return result

        # Substitution: :s/pat/rep/[flags]  or :%s/pat/rep/[flags]
        sub_match = re.match(r"(%?)s/([^/]*)/([^/]*)/?(g?)", cmd)
        if sub_match:
            whole_file = bool(sub_match.group(1))
            pat = sub_match.group(2)
            rep = sub_match.group(3)
            flags = sub_match.group(4)
            global_flag = "g" in flags
            self._save_undo()
            rows = range(len(self._lines)) if whole_file else [self._row]
            try:
                for ri in rows:
                    if global_flag:
                        self._lines[ri] = re.sub(pat, rep, self._lines[ri])
                    else:
                        self._lines[ri] = re.sub(pat, rep, self._lines[ri], count=1)
                result["message"] = f"Substitution done"
                self._used_motions.append(":s/pattern/replace/")
            except re.error as e:
                result["message"] = f"Bad pattern: {e}"
            return result

        # :g/pattern/d
        g_match = re.match(r"g/([^/]+)/d", cmd)
        if g_match:
            pat = g_match.group(1)
            self._save_undo()
            try:
                self._lines = [ln for ln in self._lines if not re.search(pat, ln)]
                if not self._lines:
                    self._lines = [""]
                self._clamp()
                self._used_motions.append(":g/pattern/d")
            except re.error:
                pass
            return result

        # :norm[al] commands
        norm_match = re.match(r"norm(?:al)? (.+)", cmd)
        if norm_match:
            cmds = norm_match.group(1)
            self._used_motions.append(":norm")
            for c in cmds:
                self.process_key(ord(c))
            return result

        result["message"] = f"Unknown command: {cmd}"
        return result

    # ── Search ────────────────────────────────────────────────────────────────

    def _handle_search_input(self, key: int) -> dict:
        result = {"action": None, "message": ""}

        if key == KEY_ESC:
            self._in_search = False
            self._search_buf = ""
            return result

        if key in (ord('\n'), ord('\r')):
            self._in_search = False
            if self._search_buf:
                self._last_search = self._search_buf
                self._search_forward = self._search_dir_forward
                self._search_next(forward=self._search_dir_forward)
                self._used_motions.append("/" if self._search_dir_forward else "?")
            self._search_buf = ""
            return result

        if key in (curses.KEY_BACKSPACE, 127, 8):
            self._search_buf = self._search_buf[:-1]
            return result

        if 32 <= key <= 126:
            self._search_buf += chr(key)

        return result

    def _search_next(self, forward: bool):
        if not self._last_search:
            return
        pat = self._last_search
        nlines = len(self._lines)
        try:
            if forward:
                for delta in range(1, nlines + 1):
                    ri = (self._row + delta) % nlines
                    m = re.search(pat, self._lines[ri])
                    if m:
                        self._row = ri
                        self._col = m.start()
                        return
                # Search current line after cursor
                m = re.search(pat, self._lines[self._row][self._col + 1:])
                if m:
                    self._col = self._col + 1 + m.start()
            else:
                for delta in range(1, nlines + 1):
                    ri = (self._row - delta) % nlines
                    line = self._lines[ri]
                    matches = list(re.finditer(pat, line))
                    if matches:
                        self._row = ri
                        self._col = matches[-1].start()
                        return
        except re.error:
            pass

    # ── Motion Helper ─────────────────────────────────────────────────────────

    def _execute_motion_key(self, key: int, count: int = 1):
        """Execute a motion key (for operator ranges). Returns nothing."""
        ch = chr(key) if 32 <= key <= 126 else ""

        if ch == "h" or key == curses.KEY_LEFT:
            for _ in range(count): self._move_left()
        elif ch == "l" or key == curses.KEY_RIGHT:
            for _ in range(count): self._move_right()
        elif ch == "j" or key == curses.KEY_DOWN:
            for _ in range(count): self._move_down()
        elif ch == "k" or key == curses.KEY_UP:
            for _ in range(count): self._move_up()
        elif ch == "w":
            for _ in range(count): self._word_forward(big=False)
        elif ch == "W":
            for _ in range(count): self._word_forward(big=True)
        elif ch == "b":
            for _ in range(count): self._word_backward(big=False)
        elif ch == "B":
            for _ in range(count): self._word_backward(big=True)
        elif ch == "e":
            for _ in range(count): self._word_end(big=False)
        elif ch == "E":
            for _ in range(count): self._word_end(big=True)
        elif ch == "0":
            self._col = 0
        elif ch == "^":
            self._col = self._first_non_blank()
        elif ch == "$":
            self._col = max(0, len(self._lines[self._row]) - 1)
        elif ch == "G":
            self._row = len(self._lines) - 1
            self._clamp_col()
        elif ch == "g":
            self._row = 0
            self._clamp_col()

    # ── Movement Primitives ───────────────────────────────────────────────────

    def _move_left(self):
        self._col = max(0, self._col - 1)

    def _move_right(self):
        line = self._lines[self._row]
        self._col = min(len(line) - 1, self._col + 1) if line else 0

    def _move_up(self):
        self._row = max(0, self._row - 1)
        self._clamp_col()

    def _move_down(self):
        self._row = min(len(self._lines) - 1, self._row + 1)
        self._clamp_col()

    def _clamp(self):
        self._row = max(0, min(self._row, len(self._lines) - 1))
        self._clamp_col()

    def _clamp_col(self):
        line = self._lines[self._row] if self._lines else ""
        if self._mode == MODE_INSERT:
            self._col = max(0, min(self._col, len(line)))
        else:
            self._col = max(0, min(self._col, max(0, len(line) - 1)))

    def _first_non_blank(self) -> int:
        line = self._lines[self._row]
        for i, c in enumerate(line):
            if not c.isspace():
                return i
        return 0

    # ── Word Motion Implementations ───────────────────────────────────────────

    @staticmethod
    def _is_word_char(c: str, big: bool) -> bool:
        if big:
            return not c.isspace()
        return c.isalnum() or c == "_"

    def _all_text(self):
        """Flatten to list of (row, col, char)."""
        result = []
        for r, line in enumerate(self._lines):
            for c, ch in enumerate(line):
                result.append((r, c, ch))
            result.append((r, len(line), "\n"))
        return result

    def _word_forward(self, big: bool):
        line = self._lines[self._row]
        col = self._col

        def is_wc(c):
            return self._is_word_char(c, big)

        # Skip current word/punctuation group
        if col < len(line) and is_wc(line[col]):
            while col < len(line) and is_wc(line[col]):
                col += 1
        elif col < len(line) and not line[col].isspace() and not is_wc(line[col]):
            while col < len(line) and not line[col].isspace() and not is_wc(line[col]):
                col += 1

        # Skip whitespace
        while True:
            if col < len(line):
                if line[col].isspace():
                    col += 1
                else:
                    break
            else:
                # Move to next line
                if self._row < len(self._lines) - 1:
                    self._row += 1
                    line = self._lines[self._row]
                    col = 0
                    # Skip leading whitespace on new line
                    while col < len(line) and line[col].isspace():
                        col += 1
                    break
                else:
                    break

        self._col = min(col, max(0, len(self._lines[self._row]) - 1))

    def _word_backward(self, big: bool):
        col = self._col
        row = self._row

        def is_wc(c):
            return self._is_word_char(c, big)

        # Move back one position
        if col > 0:
            col -= 1
        elif row > 0:
            row -= 1
            col = max(0, len(self._lines[row]) - 1)
            self._row = row

        line = self._lines[self._row]
        col = min(col, len(line) - 1) if line else 0

        # Skip whitespace
        while col >= 0 and (col >= len(line) or line[col].isspace()):
            if col > 0:
                col -= 1
            elif self._row > 0:
                self._row -= 1
                line = self._lines[self._row]
                col = max(0, len(line) - 1)
            else:
                break

        line = self._lines[self._row]
        if not line or col >= len(line):
            self._col = 0
            return

        # Find start of current word
        if is_wc(line[col]):
            while col > 0 and is_wc(line[col - 1]):
                col -= 1
        else:
            while col > 0 and not line[col - 1].isspace() and not is_wc(line[col - 1]):
                col -= 1

        self._col = max(0, col)

    def _word_end(self, big: bool):
        col = self._col
        row = self._row
        line = self._lines[row]

        def is_wc(c):
            return self._is_word_char(c, big)

        # Move forward one if not at end
        if col + 1 < len(line):
            col += 1
        elif row + 1 < len(self._lines):
            row += 1
            self._row = row
            line = self._lines[row]
            col = 0

        # Skip whitespace
        while col < len(line) and line[col].isspace():
            col += 1
            if col >= len(line) and row + 1 < len(self._lines):
                row += 1
                self._row = row
                line = self._lines[row]
                col = 0

        line = self._lines[self._row]
        # Move to end of word
        if col < len(line) and is_wc(line[col]):
            while col + 1 < len(line) and is_wc(line[col + 1]):
                col += 1
        elif col < len(line):
            while col + 1 < len(line) and not line[col + 1].isspace() and not is_wc(line[col + 1]):
                col += 1

        self._col = max(0, min(col, len(self._lines[self._row]) - 1))

    def _word_end_backward(self, big: bool):
        """ge / gE motion."""
        col = self._col
        row = self._row

        def is_wc(c):
            return self._is_word_char(c, big)

        # Move back one
        if col > 0:
            col -= 1
        elif row > 0:
            row -= 1
            self._row = row
            col = max(0, len(self._lines[row]) - 1)

        line = self._lines[self._row]
        # Skip whitespace going back
        while col >= 0 and (col >= len(line) or line[col].isspace()):
            if col > 0:
                col -= 1
            elif self._row > 0:
                self._row -= 1
                line = self._lines[self._row]
                col = max(0, len(line) - 1)
            else:
                break

        line = self._lines[self._row]
        if not line:
            self._col = 0
            return

        # Now at end of a word — find start, then go to end of that word
        col = min(col, len(line) - 1)
        if is_wc(line[col]):
            while col > 0 and is_wc(line[col - 1]):
                col -= 1
            # col is now start — find end
            while col + 1 < len(line) and is_wc(line[col + 1]):
                col += 1
        self._col = col

    # ── Find-char ────────────────────────────────────────────────────────────

    def _do_find_char(self, cmd: str, char: str, count: int):
        self._last_find_char = char
        self._last_find_cmd = cmd
        line = self._lines[self._row]
        col = self._col
        found = 0

        if cmd == "f":
            for i in range(col + 1, len(line)):
                if line[i] == char:
                    found += 1
                    if found >= count:
                        self._col = i
                        return
        elif cmd == "F":
            for i in range(col - 1, -1, -1):
                if line[i] == char:
                    found += 1
                    if found >= count:
                        self._col = i
                        return
        elif cmd == "t":
            for i in range(col + 1, len(line)):
                if line[i] == char:
                    found += 1
                    if found >= count:
                        self._col = max(0, i - 1)
                        return
        elif cmd == "T":
            for i in range(col - 1, -1, -1):
                if line[i] == char:
                    found += 1
                    if found >= count:
                        self._col = min(len(line) - 1, i + 1)
                        return

    # ── Text Extraction / Delete ──────────────────────────────────────────────

    def _extract_range(self, r1: int, c1: int, r2: int, c2: int) -> str:
        """Extract text between two positions (inclusive of both ends)."""
        if r1 == r2:
            return self._lines[r1][c1:c2 + 1]
        parts = [self._lines[r1][c1:]]
        for ri in range(r1 + 1, r2):
            parts.append(self._lines[ri])
        parts.append(self._lines[r2][:c2 + 1])
        return "\n".join(parts)

    def _delete_range(self, r1: int, c1: int, r2: int, c2: int):
        """Delete text from (r1,c1) to (r2,c2) inclusive."""
        if r1 == r2:
            line = self._lines[r1]
            self._lines[r1] = line[:c1] + line[c2 + 1:]
            return
        # Multi-line
        first = self._lines[r1][:c1]
        last = self._lines[r2][c2 + 1:]
        self._lines[r1] = first + last
        del self._lines[r1 + 1:r2 + 1]

    # ── Visual helpers ────────────────────────────────────────────────────────

    def _get_visual_text(self) -> str:
        vr = self.get_visual_range()
        if not vr:
            return ""
        (r1, c1), (r2, c2) = vr
        if self._mode == MODE_VISUAL_LINE:
            lines = self._lines[r1:r2 + 1]
            return "\n".join(lines) + "\n"
        return self._extract_range(r1, c1, r2, c2)

    def _delete_visual(self):
        vr = self.get_visual_range()
        if not vr:
            return
        (r1, c1), (r2, c2) = vr
        if self._mode == MODE_VISUAL_LINE:
            del self._lines[r1:r2 + 1]
            if not self._lines:
                self._lines = [""]
            self._row = min(r1, len(self._lines) - 1)
            self._col = self._first_non_blank()
        else:
            self._delete_range(r1, c1, r2, c2)
            self._row, self._col = r1, c1
            self._clamp()

    def _visual_indent(self, direction: str):
        vr = self.get_visual_range()
        if not vr:
            return
        (r1, _), (r2, _) = vr
        self._save_undo()
        for ri in range(r1, min(r2 + 1, len(self._lines))):
            if direction == ">":
                self._lines[ri] = "    " + self._lines[ri]
            else:
                if self._lines[ri].startswith("    "):
                    self._lines[ri] = self._lines[ri][4:]
                elif self._lines[ri].startswith("\t"):
                    self._lines[ri] = self._lines[ri][1:]

    def _visual_toggle_case(self):
        vr = self.get_visual_range()
        if not vr:
            return
        (r1, c1), (r2, c2) = vr
        for ri in range(r1, r2 + 1):
            line = list(self._lines[ri])
            ci_start = c1 if ri == r1 else 0
            ci_end = c2 if ri == r2 else len(line) - 1
            for ci in range(ci_start, ci_end + 1):
                if ci < len(line):
                    line[ci] = line[ci].upper() if line[ci].islower() else line[ci].lower()
            self._lines[ri] = "".join(line)

    def _visual_to_lower(self):
        vr = self.get_visual_range()
        if not vr:
            return
        (r1, c1), (r2, c2) = vr
        for ri in range(r1, r2 + 1):
            line = list(self._lines[ri])
            ci_start = c1 if ri == r1 else 0
            ci_end = c2 if ri == r2 else len(line) - 1
            for ci in range(ci_start, ci_end + 1):
                if ci < len(line):
                    line[ci] = line[ci].lower()
            self._lines[ri] = "".join(line)

    def _visual_to_upper(self):
        vr = self.get_visual_range()
        if not vr:
            return
        (r1, c1), (r2, c2) = vr
        for ri in range(r1, r2 + 1):
            line = list(self._lines[ri])
            ci_start = c1 if ri == r1 else 0
            ci_end = c2 if ri == r2 else len(line) - 1
            for ci in range(ci_start, ci_end + 1):
                if ci < len(line):
                    line[ci] = line[ci].upper()
            self._lines[ri] = "".join(line)

    # ── Undo / Redo ───────────────────────────────────────────────────────────

    def _save_undo(self):
        self._undo_stack.append((list(self._lines), self._row, self._col))
        self._redo_stack.clear()
        if len(self._undo_stack) > 100:
            self._undo_stack.pop(0)

    def _do_undo(self):
        if self._undo_stack:
            self._redo_stack.append((list(self._lines), self._row, self._col))
            lines, row, col = self._undo_stack.pop()
            self._lines = lines
            self._row = row
            self._col = col

    def _do_redo(self):
        if self._redo_stack:
            self._undo_stack.append((list(self._lines), self._row, self._col))
            lines, row, col = self._redo_stack.pop()
            self._lines = lines
            self._row = row
            self._col = col

    # ── Macro playback ────────────────────────────────────────────────────────

    def _play_macro(self, macro_str: str, count: int = 1) -> dict:
        self._macro_playing = True
        result = {"action": None, "message": ""}
        try:
            for _ in range(count):
                for ch in macro_str:
                    r = self.process_key(ord(ch))
                    if r.get("action") == "quit":
                        result = r
                        return result
        finally:
            self._macro_playing = False
        return result

    # ── Misc helpers ──────────────────────────────────────────────────────────

    def _word_under_cursor(self) -> str:
        line = self._lines[self._row]
        if not line or self._col >= len(line):
            return ""
        col = self._col
        start = col
        while start > 0 and (line[start - 1].isalnum() or line[start - 1] == "_"):
            start -= 1
        end = col
        while end < len(line) and (line[end].isalnum() or line[end] == "_"):
            end += 1
        return line[start:end]
