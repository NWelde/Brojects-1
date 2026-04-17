"""
VimQuest Story Content — narrative text, ASCII art, and motion descriptions.
"""

# ── ASCII Art ─────────────────────────────────────────────────────────────────

TITLE_ART = r"""
 __   ___           ____                  _
 \ \ / (_)_ __ ___ / __ \ _   _  ___  ___| |_
  \ V /| | '_ ` _ \ |  | | | | |/ _ \/ __| __|
   | | | | | | | | | |__| | |_| |  __/\__ \ |_
   |_| |_|_| |_| |_|\___\_\\__,_|\___||___/\__|

   Chronicles of the Editor Mage
   ══════════════════════════════
   Master the Ancient Art of Vim
"""

VICTORY_ART = r"""
   ★  ★  ★  ★  ★  ★  ★  ★  ★  ★  ★  ★  ★
   ★                                       ★
   ★    V I C T O R Y                      ★
   ★    ═══════════                        ★
   ★    You have mastered the Way of Vim!  ★
   ★    The Editor Mage title is yours.    ★
   ★                                       ★
   ★  ★  ★  ★  ★  ★  ★  ★  ★  ★  ★  ★  ★
"""

GAME_OVER_ART = r"""
   ╔══════════════════════════════════════╗
   ║                                      ║
   ║         G A M E   O V E R           ║
   ║         ═════════════════           ║
   ║   Your cursor has been defeated.    ║
   ║   But the Way of Vim endures...     ║
   ║                                      ║
   ╚══════════════════════════════════════╝
"""

# ── Motion Hints ──────────────────────────────────────────────────────────────

MOTION_HINTS = {
    # Chapter 1 — hjkl
    "h": "Move left one character",
    "j": "Move down one line",
    "k": "Move up one line",
    "l": "Move right one character",
    # Chapter 2 — word motions
    "w": "Jump to start of next word",
    "W": "Jump to start of next WORD (whitespace-separated)",
    "b": "Jump back to start of previous word",
    "B": "Jump back to start of previous WORD",
    "e": "Jump to end of current/next word",
    "E": "Jump to end of current/next WORD",
    "ge": "Jump to end of previous word (backward)",
    "gE": "Jump to end of previous WORD (backward)",
    # Chapter 3 — line motions
    "0": "Jump to start of line (column 0)",
    "^": "Jump to first non-blank character of line",
    "$": "Jump to end of line",
    "gg": "Jump to first line of file",
    "G": "Jump to last line of file (or line N with count)",
    "[n]G": "Jump to line N",
    # Chapter 4 — find char
    "f{char}": "Find char forward on current line",
    "F{char}": "Find char backward on current line",
    "t{char}": "Jump to just before char (forward)",
    "T{char}": "Jump to just after char (backward)",
    ";": "Repeat last f/F/t/T forward",
    ",": "Repeat last f/F/t/T backward",
    # Chapter 5 — search
    "/": "Search forward for pattern",
    "?": "Search backward for pattern",
    "n": "Jump to next search match",
    "N": "Jump to previous search match",
    "*": "Search for word under cursor (forward)",
    "#": "Search for word under cursor (backward)",
    # Chapter 6 — insert entry
    "i": "Insert before cursor",
    "a": "Append after cursor",
    "o": "Open new line below and insert",
    "O": "Open new line above and insert",
    "I": "Insert at start of line",
    "A": "Append at end of line",
    # Chapter 7 — delete
    "x": "Delete character under cursor",
    "X": "Delete character before cursor",
    "dd": "Delete current line",
    "D": "Delete to end of line",
    "dw": "Delete to start of next word",
    "db": "Delete to start of previous word",
    "diw": "Delete inner word (without surrounding spaces)",
    "daw": "Delete a word (with surrounding spaces)",
    "d$": "Delete to end of line",
    "d0": "Delete to start of line",
    # Chapter 8 — change
    "cc": "Change entire line",
    "C": "Change to end of line",
    "cw": "Change to start of next word",
    "ciw": "Change inner word",
    'ci"': 'Change text inside double quotes',
    "ca(": "Change text inside (and including) parentheses",
    "caw": "Change a word (with surrounding space)",
    # Chapter 9 — yank/put
    "yy": "Yank (copy) current line",
    "yw": "Yank to start of next word",
    "yiw": "Yank inner word",
    "y$": "Yank to end of line",
    "p": "Put (paste) after cursor/line",
    "P": "Put (paste) before cursor/line",
    # Chapter 10 — counts
    "[n]motion": "Repeat motion N times (e.g. 5j, 3w, 10l)",
    # Chapter 11 — visual mode
    "v": "Enter characterwise Visual mode",
    "V": "Enter linewise Visual mode",
    "Ctrl-V": "Enter blockwise Visual mode",
    "gv": "Re-select last visual selection",
    "d (visual)": "Delete visual selection",
    "y (visual)": "Yank visual selection",
    "c (visual)": "Change visual selection",
    "> (visual)": "Indent visual selection",
    "< (visual)": "Dedent visual selection",
    # Chapter 12 — text objects
    "iw": "Inner word (no surrounding space)",
    "aw": "A word (with surrounding space)",
    'i"': "Inner double-quoted string",
    'a"': "A double-quoted string (with quotes)",
    "i'": "Inner single-quoted string",
    "a'": "A single-quoted string (with quotes)",
    "i(": "Inner parentheses content",
    "a(": "Parentheses and content",
    "i[": "Inner bracket content",
    "a[": "Bracket and content",
    "i{": "Inner brace content",
    "a{": "Brace and content",
    "ip": "Inner paragraph",
    "ap": "A paragraph",
    # Chapter 13 — marks
    "m{a}": "Set mark at letter a–z",
    "'{a}": "Jump to line of mark a",
    "`{a}": "Jump to exact position of mark a",
    "''": "Jump back to previous position (line)",
    "``": "Jump back to exact previous position",
    # Chapter 14 — registers
    '"[reg]y': "Yank into named register",
    '"[reg]p': "Paste from named register",
    '"_': "Black hole register (discard)",
    "numbered registers": "0–9 hold recent yanks/deletes",
    # Chapter 15 — macros
    "q{a}": "Start recording macro into register a",
    "q (stop)": "Stop recording macro",
    "@{a}": "Play macro from register a",
    "@@": "Repeat last played macro",
    # Chapter 16 — replace
    "r{char}": "Replace character under cursor with char",
    "R": "Enter Replace mode (overwrite characters)",
    # Chapter 17 — undo/redo
    "u": "Undo last change",
    "Ctrl-r": "Redo (undo the undo)",
    "U": "Undo all changes to current line",
    # Chapter 18 — windows
    "Ctrl-w s": "Split window horizontally",
    "Ctrl-w v": "Split window vertically",
    "Ctrl-w h/j/k/l": "Move between splits",
    "Ctrl-w c": "Close current split",
    # Chapter 19 — ex commands
    ":s/pattern/replace/": "Substitute on current line",
    ":%s": "Substitute across entire file",
    ":g/pattern/d": "Delete all lines matching pattern",
    ":[n]": "Go to line number n",
    ":norm": "Execute Normal mode command on a range",
    # Chapter 20
    "Esc": "Return to Normal mode",
    ":": "Enter Command-line mode",
    "?": "Search backward",
}

# ── Chapter Stories ───────────────────────────────────────────────────────────

CHAPTER_STORIES = {
    1: {
        "intro": (
            "You open your eyes in a dimly lit chamber. Ancient runes glow on the walls, "
            "and a spectral voice fills the air: 'Welcome, Initiate. You have been chosen "
            "to learn the Way of Vim — the sacred art of editing text with pure intention.'\n\n"
            "Before you stands the Guardian of the Sanctuary, a towering figure made of "
            "shimmering keystrokes. 'First,' it says, 'you must master the Sacred Four "
            "Directions: h, j, k, and l. These are your compass. Arrow keys are for the "
            "uninitiated. Here, you move with purpose.'"
        ),
        "outro": (
            "The Guardian nods slowly. 'You have proven yourself worthy of the Sacred Four "
            "Directions. The hjkl keys will carry you through many battles. But the Sanctuary "
            "holds deeper secrets — words, lines, and patterns await your mastery.'\n\n"
            "A door of light opens before you."
        ),
        "challenge_intros": [
            "A sacred inscription glows on the wall. The Guardian points to a rune at the far end. 'Reach it,' it commands.",
            "The Guardian gestures downward. 'Descend to the lower rune. Use j to move down.'",
            "Two runes glow — one above, one below. 'Navigate between them with k and j.'",
            "The final trial: 'Navigate the grid to reach the golden rune. Use all four directions.'",
        ],
        "art": "",
    },
    2: {
        "intro": (
            "The Word Forest stretches before you, its canopy formed from interlocking "
            "sentences. Ancient word-spirits drift between syllables. The Forest Elder "
            "materializes from the mist:\n\n"
            "'In the Forest of Words, every space is a boundary, every word a stepping "
            "stone. w leaps forward to the start of the next word. b retreats to the "
            "start of the previous. e lands on the end of the current word. W, B, E do "
            "the same but leap only on whitespace. Master these, and the forest will "
            "part before you.'"
        ),
        "outro": (
            "The Elder bows. 'You move through words like wind through leaves. The Word "
            "Forest acknowledges you as a true navigator of text. But words alone are not "
            "enough — a line has a beginning and an end. The Line Bridge awaits.'"
        ),
        "challenge_intros": [
            "A glowing tome lies open. 'Reach the rune word by word,' the Elder instructs.",
            "A spirit has scattered words backward. 'Retrieve the first word by moving back.'",
            "A code fragment from a corrupted scroll. 'Use W to leap over punctuation-laden tokens.'",
            "The Elder weaves three lines of magical text. 'Navigate using e — land on word endings.'",
            "The final forest challenge: 'Use a combination of word motions to reach the hidden glyph.'",
        ],
        "art": "",
    },
    3: {
        "intro": (
            "The Line Bridge spans a vast chasm of whitespace. Below, forgotten characters "
            "tumble into the void. The Bridge Keeper, an ancient cursor, speaks:\n\n"
            "'A line has structure. 0 returns you to the very beginning — column zero. "
            "^ finds the first real character, skipping leading spaces. $ leaps to the "
            "end. And gg and G carry you between the first and last lines of all text. "
            "These are the anchors of your world. Learn them.'"
        ),
        "outro": (
            "The Bridge Keeper stamps the bridge with approval. 'You now command the "
            "extremes of every line and file. The Search Caves await — where patterns "
            "hide in darkness, and you must learn to illuminate them.'"
        ),
        "challenge_intros": [
            "The Bridge Keeper points to line start. 'Jump to the first character with 0.'",
            "A leading space hides the real content. 'Use ^ to find the first non-blank character.'",
            "The line stretches far. 'Reach its end with $.'",
            "'The ancient inscription is on the last line. Use G to leap there instantly.'",
            "'Navigate between extremes — first line to last and back — using gg and G.'",
        ],
        "art": "",
    },
    4: {
        "intro": (
            "The Find Caves glitter with hidden characters. Deep in the rock face, specific "
            "letters pulse with power. The Cave Warden speaks:\n\n"
            "'f{char} darts your cursor to the next occurrence of char on this line. "
            "F{char} searches backward. t{char} stops just before the target — perfect "
            "for operators. T{char} stops just after, going backward. ; repeats the "
            "last find. , reverses it. Precision is power here.'"
        ),
        "outro": (
            "The Cave Warden nods. 'Your eyes are sharp and your cursor true. The "
            "Find motions will serve you in every edit battle. But some prey hides "
            "across many lines — the Search Wastes hold those challenges.'"
        ),
        "challenge_intros": [
            "A character glows on the line. 'Find it with f{char}.'",
            "The target hides behind you. 'Use F to search backward.'",
            "The operator needs a precise landing. 'Use t to stop just before the target.'",
            "'The ; key repeats your last find. Use it to chain multiple finds.'",
            "'Navigate this line using f, F, t, T, ; and , to reach the marked position.'",
        ],
        "art": "",
    },
    5: {
        "intro": (
            "The Search Wastes stretch endlessly — a desert where patterns hide in the "
            "dunes. The Search Oracle speaks from a swirling vortex:\n\n"
            "'/ searches forward for a pattern. ? searches backward. After a match, "
            "n finds the next occurrence, N the previous. * searches for the word under "
            "your cursor. # does the same, backward. These are your eyes across vast distances.'"
        ),
        "outro": (
            "The Oracle nods. 'You have learned to see across the wasteland. Patterns "
            "cannot hide from you now. The Mage Academy awaits — where you will learn "
            "to not just navigate, but to create.'"
        ),
        "challenge_intros": [
            "A pattern hides in the text. 'Use / to search forward and find it.'",
            "'Search backward with ? to locate the target.'",
            "'Use n to jump between all occurrences of your last search.'",
            "'* searches for the word under your cursor. Try it.'",
            "'Combine search with n and N to navigate between all matches.'",
        ],
        "art": "",
    },
    6: {
        "intro": (
            "The Mage Academy rises from the plains — a grand tower where the art of "
            "creation is taught. You have learned to navigate; now you will learn to change.\n\n"
            "The Archmage greets you: 'i places you in Insert mode BEFORE the cursor. "
            "a places you AFTER — perfect for appending. o opens a new line BELOW and enters "
            "Insert. O opens above. I leaps to line start before inserting. A leaps to line end. "
            "Six doors into creation. Learn them all.'"
        ),
        "outro": (
            "The Archmage applauds. 'i, a, o, O, I, A — each one positions you perfectly "
            "before the text flows from your fingers. But creation alone is incomplete without "
            "destruction. The Deletion Dungeon awaits.'"
        ),
        "challenge_intros": [
            "A spell scroll is missing its closing word. 'Append the word with a.'",
            "The academy register lacks a header line. 'Add it above with O.'",
            "A configuration is missing a value. 'Use A to append at the end of the line.'",
            "A function body is empty. 'Use o to open a new line below and fill it.'",
            "'Use i to insert at the exact cursor position — precision is required.'",
            "'Demonstrate mastery of all six insert entry points in sequence.'",
        ],
        "art": "",
    },
    7: {
        "intro": (
            "The Deletion Dungeon smells of erased characters and deleted lines. "
            "A hooded figure — the Delete Demon — speaks:\n\n"
            "'x deletes the character under cursor. X deletes before it. dd deletes "
            "the entire line. D deletes from cursor to line end. dw deletes a word. "
            "diw deletes the inner word without touching surrounding spaces. daw "
            "deletes the word and adjacent whitespace. Every deletion feeds the void.'"
        ),
        "outro": (
            "The Delete Demon bows. 'You have mastered destruction with precision. "
            "But deletion without purpose is chaos — the Change Citadel will teach "
            "you to delete and create in a single breath.'"
        ),
        "challenge_intros": [
            "An extra character corrupts the spell. 'Remove it with x.'",
            "An entire line is incorrect. 'Delete it entirely with dd.'",
            "The tail of the line is wrong. 'Delete to end of line with D.'",
            "'Delete a word with dw — precision matters, do not delete too much.'",
            "'Delete the inner word with diw, leaving surrounding spaces intact.'",
            "'Use daw to delete the word AND the surrounding whitespace.'",
        ],
        "art": "",
    },
    8: {
        "intro": (
            "The Change Citadel towers above the plains — a place where destruction "
            "and creation happen in the same breath.\n\n"
            "The Change Chancellor speaks: 'cc changes the entire line — deletes it "
            "and drops you into Insert mode. C changes from cursor to end of line. "
            "cw changes to next word start. ciw changes the inner word. ci\" changes "
            "text inside quotes. ca( changes inside and including parentheses. "
            "Change is the most powerful edit — delete and create in one motion.'"
        ),
        "outro": (
            "The Chancellor seals the citadel door behind you. 'Change operators are "
            "the essence of refactoring. One motion to replace — no separate delete "
            "and insert. The Yank Vault holds the next mystery: copying without changing.'"
        ),
        "challenge_intros": [
            "A line needs complete replacement. 'Use cc to change the entire line.'",
            "Only the tail of the line is wrong. 'Use C to change from cursor to end.'",
            "'Use cw to change a single word to something new.'",
            "'Change the inner word with ciw — leave surrounding spaces untouched.'",
            "'Change text inside quotes using ci\".'",
            "'Change text inside parentheses including the parens with ca(.'",
        ],
        "art": "",
    },
    9: {
        "intro": (
            "The Yank Vault gleams with preserved text — a treasure house of copied "
            "content. The Vault Keeper speaks:\n\n"
            "'yy yanks the entire current line. yw yanks to the next word start. "
            "yiw yanks the inner word. y$ yanks to end of line. p pastes AFTER "
            "the cursor (or below for line yanks). P pastes BEFORE. The unnamed "
            "register holds your last yank — use it wisely.'"
        ),
        "outro": (
            "The Vault Keeper hands you a golden register token. 'You can now preserve "
            "and duplicate text at will. The Count Kingdom awaits — where you will learn "
            "to multiply your motions for maximum efficiency.'"
        ),
        "challenge_intros": [
            "Duplicate the line below using yy then p.",
            "'Yank a word with yiw, then paste it elsewhere with p.'",
            "'Use y$ to yank the rest of the line, then paste with P above.'",
            "'Yank two lines and paste them in a new location.'",
            "'Combine yank and paste to rearrange lines without retyping.'",
        ],
        "art": "",
    },
    10: {
        "intro": (
            "The Count Kingdom is a land of multiplied power. Every motion here echoes "
            "many times over. The Count King booms from his throne:\n\n"
            "'In Vim, a number before any motion repeats it that many times. '5j' moves "
            "down five lines. '3w' jumps three words forward. '10l' moves ten characters "
            "right. '2dd' deletes two lines. '4p' pastes four times. Learn to count, and "
            "a hundred keystrokes become one.'"
        ),
        "outro": (
            "The Count King raises his scepter. 'You think in multiples now. A single "
            "counted command replaces a dozen repetitions. The Visual Realm awaits — "
            "where you will select, not just move.'"
        ),
        "challenge_intros": [
            "'Use 5j to jump down five lines in a single command.'",
            "'Use 3w to jump three words forward at once.'",
            "'Delete four lines with 4dd — count your deletions.'",
            "'Use 10l to move ten characters right in one command.'",
            "'Combine counts with operators: 2dw, 3yy, 5p.'",
        ],
        "art": "",
    },
    11: {
        "intro": (
            "The Visual Realm shimmers with selected text — glowing regions of highlighted "
            "characters. The Visual Sovereign speaks:\n\n"
            "'v enters characterwise Visual mode. V enters linewise — selects whole lines. "
            "Ctrl-V enters blockwise — a rectangle of text. Once selected, d deletes, "
            "y yanks, c changes, > indents, < dedents. gv re-selects your last selection. "
            "Visual mode lets you see exactly what you will operate on.'"
        ),
        "outro": (
            "The Sovereign gestures at the glowing selection. 'You can now select with "
            "precision and operate with confidence. Text Objects await — the final key "
            "to selecting by meaning, not by movement.'"
        ),
        "challenge_intros": [
            "'Enter Visual mode with v, select three words, then delete with d.'",
            "'Use V to select entire lines, then yank with y and paste below.'",
            "'Use Ctrl-V for block selection — select a column and delete it.'",
            "'Select a region with v, then indent it with >.'",
            "'Use gv to re-select your last visual selection and operate again.'",
        ],
        "art": "",
    },
    12: {
        "intro": (
            "The Text Object Temple rises before you — a place where selections are "
            "defined by meaning, not by distance.\n\n"
            "The High Priest of Objects speaks: 'iw selects inner word. aw selects "
            "a word with spaces. i\" selects inside double quotes. a\" includes the quotes. "
            "i( and a( work with parentheses. i[ and a[ with brackets. i{ and a{ with braces. "
            "ip and ap select paragraphs. Combine with operators: diw, ciw, yiw, vi\".'"
        ),
        "outro": (
            "The High Priest bows. 'Text objects are the language of intent. You no "
            "longer say WHERE to edit — you say WHAT to edit. The Mark Shrine awaits, "
            "where positions in text become sacred bookmarks.'"
        ),
        "challenge_intros": [
            "'Delete the inner word at cursor with diw.'",
            "'Change the text inside double quotes with ci\".'",
            "'Yank the content inside parentheses with yi(.'",
            "'Delete a word and its surrounding space with daw.'",
            "'Use vip to visually select an entire paragraph.'",
        ],
        "art": "",
    },
    13: {
        "intro": (
            "The Mark Shrine is a quiet place of pinned positions. Glowing runes mark "
            "specific spots in the text. The Shrine Keeper speaks:\n\n"
            "'ma sets mark a at the current position. \\'a jumps to the LINE of mark a. "
            "`a jumps to the EXACT position of mark a. \\'\\'  jumps back to where you just "
            "were (line). `` jumps to the exact previous position. Marks let you teleport "
            "through files with perfect recall.'"
        ),
        "outro": (
            "The Shrine Keeper lights a golden rune. 'You have learned to pin the text "
            "and return at will. The Register Vault holds even more power — named "
            "clipboards for complex editing operations.'"
        ),
        "challenge_intros": [
            "'Set mark a with ma, navigate away, then return with \\'a.'",
            "'Set mark b, jump to the end of the file, then return to exact position with `b.'",
            "'\\'\\' jumps back to where you were — use it after a long navigation.'",
            "'Mark two positions and jump between them rapidly.'",
        ],
        "art": "",
    },
    14: {
        "intro": (
            "The Register Vault glitters with named clipboards — each letter a separate "
            "container for text. The Registrar speaks:\n\n"
            "'\"ay yanks into register a. \"ap pastes from register a. \"_ is the black "
            "hole register — deletions go there without overwriting your unnamed register. "
            "Registers 0-9 hold recent yanks and deletes. The system clipboard lives in "
            "\"+ and \"*. Multiple registers mean multiple clipboards — use them.'"
        ),
        "outro": (
            "The Registrar seals the vault. 'Named registers free you from the tyranny "
            "of a single clipboard. The Macro Foundry awaits — where you will record "
            "sequences of commands to replay on demand.'"
        ),
        "challenge_intros": [
            "'Yank a word into register a with \"ayiw, then paste it elsewhere with \"ap.'",
            "'Delete a line into the black hole register with \"_dd — your unnamed register stays clean.'",
            "'Use register b to hold one snippet and register c to hold another, then paste both.'",
            "'Use numbered register 0 — it holds your last explicit yank.'",
        ],
        "art": "",
    },
    15: {
        "intro": (
            "The Macro Foundry rumbles with repeated keystrokes captured in crystal "
            "vials. The Macro Master speaks:\n\n"
            "'qa starts recording a macro into register a. Every keystroke is captured. "
            "q stops recording. @a plays the macro back. @@ repeats the last played macro. "
            "A count before @a plays it N times. Macros let you automate repetitive edits "
            "with a single recorded sequence.'"
        ),
        "outro": (
            "The Macro Master pockets the glowing vial. 'You can now bottle your edits "
            "and release them a thousand times. The Replace Chamber is next — small "
            "changes to single characters or entire overwrite sessions.'"
        ),
        "challenge_intros": [
            "'Record a macro with qa that adds a semicolon to end of line, then play it with @a.'",
            "'Record a macro to fix a pattern, then use 5@@ to apply it five times.'",
            "'Create a macro that navigates, edits, and moves to the next line — then loop it.'",
        ],
        "art": "",
    },
    16: {
        "intro": (
            "The Replace Chamber is simple but precise. The Replace Rogue speaks:\n\n"
            "'r{char} replaces the single character under the cursor with char — no mode "
            "switch needed. R enters Replace mode, where every character you type overwrites "
            "the existing one. Escape exits Replace mode. These are surgical tools — "
            "use them when you need to fix one character without disturbing the rest.'"
        ),
        "outro": (
            "The Rogue salutes. 'Replace is swift and clean — no delete, no insert, just "
            "overwrite. The Undo Shrine awaits — because every action needs its reverse.'"
        ),
        "challenge_intros": [
            "'A single character is wrong. Fix it with r{char}.'",
            "'Enter Replace mode with R and overwrite a section of text.'",
            "'Use r to fix multiple characters one by one without entering Insert mode.'",
        ],
        "art": "",
    },
    17: {
        "intro": (
            "The Undo Shrine is a peaceful place, lit by the soft glow of reversed "
            "actions. The Undo Oracle speaks:\n\n"
            "'u undoes your last change. Ctrl-r redoes what was undone. U undoes all "
            "changes to the current line (use with care). Vim maintains a full tree of "
            "your edit history — not just a single undo stack. Every mistake is "
            "recoverable. Every path is preserved.'"
        ),
        "outro": (
            "The Oracle smiles. 'With undo and redo, no mistake is permanent. "
            "The Window Workshop is next — splitting the view to work on multiple "
            "files at once.'"
        ),
        "challenge_intros": [
            "'Make a change, then undo it with u.'",
            "'Undo multiple changes with repeated u presses.'",
            "'Undo a change, then redo it with Ctrl-r.'",
            "'Use U to undo all changes to the current line.'",
        ],
        "art": "",
    },
    18: {
        "intro": (
            "The Window Workshop is a hall of mirrors — the same text visible in "
            "multiple panes simultaneously. The Windowsmith speaks:\n\n"
            "'Ctrl-w s splits horizontally. Ctrl-w v splits vertically. "
            "Ctrl-w h/j/k/l moves between splits. Ctrl-w c closes the current split. "
            "Each split is a window into the same buffer or a different one. "
            "Splits let you reference one section while editing another.'"
        ),
        "outro": (
            "The Windowsmith folds the workshop away. 'You can now divide your view "
            "and conquer complex files. The Ex Command Forge awaits — the command line "
            "of Vim, where you wield powerful batch operations.'"
        ),
        "challenge_intros": [
            "'Open a horizontal split with Ctrl-w s, then move to it with Ctrl-w j.'",
            "'Open a vertical split with Ctrl-w v, then navigate back with Ctrl-w h.'",
            "'Open multiple splits and close them one by one with Ctrl-w c.'",
        ],
        "art": "",
    },
    19: {
        "intro": (
            "The Ex Command Forge blazes with colon-powered commands. The Ex Artificer "
            "speaks:\n\n"
            "':s/pattern/replace/ substitutes on the current line. :%s substitutes across "
            "the entire file. :g/pattern/d deletes all lines matching pattern. :[n] jumps "
            "to line n. :norm executes a normal-mode command sequence on a range of lines. "
            "The command line is the forge where mass edits are hammered into shape.'"
        ),
        "outro": (
            "The Artificer quenches the forge. 'With ex commands, you can transform "
            "entire files with a single line. One final challenge remains — the Grand "
            "Arena, where all your skills are tested together.'"
        ),
        "challenge_intros": [
            "':s/old/new/ — substitute the first match on the current line.'",
            "':%s/pattern/replace/g — global substitution across the entire file.'",
            "':g/pattern/d — delete all lines containing the pattern.'",
            "':norm i# — prepend a comment character to all lines in a range.'",
        ],
        "art": "",
    },
    20: {
        "intro": (
            "The Grand Arena. All paths have led here.\n\n"
            "Vimicus himself stands before you — the legendary Editor Mage who first "
            "discovered the Way of Vim. He speaks:\n\n"
            "'You have learned the Sacred Four Directions. You have mastered words, "
            "lines, search, and find. You have wielded insert, delete, change, and yank. "
            "You have counted, selected, used text objects, marks, and registers. You have "
            "recorded macros, replaced characters, undone mistakes, split windows, and "
            "forged ex commands.\n\n"
            "Now prove that all of this lives in your fingers, not just your mind.'"
        ),
        "outro": (
            "Vimicus bows deeply.\n\n"
            "'You have done what few achieve. The Way of Vim is now part of you — not "
            "a set of commands to remember, but a language your fingers speak without "
            "thought.\n\n"
            "Go forth, Editor Mage. Every buffer is your canvas. Every keystroke, "
            "perfectly placed. The cursor is yours to command.'"
        ),
        "challenge_intros": [
            "'The Grand Trial begins. Navigate, delete, and replace with precision.'",
            "'A complex refactoring task. Apply all motion types to complete it.'",
            "'The final challenge: combine search, operators, and text objects for the ultimate edit.'",
        ],
        "art": "",
    },
}
