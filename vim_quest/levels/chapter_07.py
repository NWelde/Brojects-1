# chapter_07.py
"""Chapter 7: Delete Magic — deletion commands."""

CHAPTER = {
    "number": 7,
    "title": "Delete Magic",
    "location": "The Deletion Dungeon",
    "motions_taught": ["x", "X", "dd", "D", "dw", "db", "diw", "daw", "d$", "d0"],
    "story_intro": (
        "The Deletion Dungeon is a shadowy place where unwanted text is banished. "
        "Its warden, a gaunt figure cloaked in strikethrough characters, greets you "
        "with a rasp: 'Creation without deletion is chaos. The dungeon holds the "
        "secrets of removal. x deletes the character under the cursor — simple and "
        "precise. X deletes the character before it. dd deletes an entire line. "
        "D deletes from cursor to line end. dw deletes from cursor to the next word "
        "start. diw deletes the inner word — the word itself, no surrounding spaces. "
        "daw deletes a word AND its surrounding space. d$ and d0 delete to line end "
        "or line start. Master deletion, and you master correction.'"
    ),
    "story_outro": (
        "The Warden watches as the last corrupt text crumbles. 'Well done,' it "
        "whispers. 'You have learned that deletion is not destruction — it is "
        "refinement. The text you leave behind is cleaner, more powerful. "
        "But deletion and insertion together are still only half the art. "
        "The Alchemy Tower teaches change — replacing what is with what should be, "
        "in a single motion. Ascend.'"
    ),
    "lesson_summary": (
        "x = delete char under cursor. X = delete char before cursor. "
        "dd = delete line. D = delete to end of line. "
        "dw = delete word forward. diw = delete inner word. daw = delete word + space. "
        "d$ = delete to line end. d0 = delete to line start."
    ),
    "boss_dialogue": (
        "Vimicus: 'dd is the sledgehammer — it removes a whole line. diw is the "
        "scalpel — it removes exactly one word. Know when to use each. And remember: "
        "deleted text goes into a register, not into the void. It can be pasted back.'"
    ),
    "challenges": [
        {
            "id": "c07_01",
            "type": "EditChallenge",
            "story": (
                "A curse has added a rogue character to the spell name. "
                "The Warden points at it coldly: 'Remove it.'"
            ),
            "instruction": "Use x to delete the extra 'z' character from 'firezball'.",
            "initial_text": "cast firezball on target",
            "initial_cursor": (0, 9),
            "target_cursor": None,
            "target_text": "cast fireball on target",
            "required_motions": ["x"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "x deletes the character under the cursor.",
                "Position your cursor on the 'z' and press x.",
                "Move to column 9 (the 'z') then press x once.",
            ],
        },
        {
            "id": "c07_02",
            "type": "EditChallenge",
            "story": (
                "A corrupted log entry has an entire line of garbage. "
                "'Delete the whole thing,' the Warden says. 'Cleanly.'"
            ),
            "instruction": "Use dd to delete the corrupted middle line.",
            "initial_text": (
                "LOG: system initialized\n"
                "LOG: ###CORRUPTED_GARBAGE_DATA###\n"
                "LOG: recovery complete"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "LOG: system initialized\n"
                "LOG: recovery complete"
            ),
            "required_motions": ["dd"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "dd deletes the entire current line.",
                "Position cursor on line 2 and press dd.",
                "dd removes the line and pulls the next line up.",
            ],
        },
        {
            "id": "c07_03",
            "type": "EditChallenge",
            "story": (
                "A function call has been corrupted with a bad argument. "
                "The Warden circles the offending word: 'Remove just that word.'"
            ),
            "instruction": "Use diw to delete the word 'CORRUPTED' from inside the function call.",
            "initial_text": "heal(player, CORRUPTED, amount)",
            "initial_cursor": (0, 13),
            "target_cursor": None,
            "target_text": "heal(player, , amount)",
            "required_motions": ["diw"],
            "required_sequence": None,
            "par": 3,
            "hints": [
                "diw means 'delete inner word' — deletes the word your cursor is on.",
                "Place cursor anywhere on 'CORRUPTED' and type diw.",
                "d + i + w removes just the word, leaving surrounding characters.",
            ],
        },
        {
            "id": "c07_04",
            "type": "EditChallenge",
            "story": (
                "A spell definition trails off into nonsense after the equals sign. "
                "'Everything from there to line end must go,' the Warden commands."
            ),
            "instruction": "Use D to delete from the cursor position to the end of the line.",
            "initial_text": "spell_power = ###INVALID GARBAGE DATA###",
            "initial_cursor": (0, 14),
            "target_cursor": None,
            "target_text": "spell_power = ",
            "required_motions": ["D"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "D deletes from the cursor to the end of the line.",
                "Position cursor on the first # and press D.",
                "D is equivalent to d$ — deletes to end of line in one keystroke.",
            ],
        },
        {
            "id": "c07_05",
            "type": "EditChallenge",
            "story": (
                "The final dungeon scroll is polluted with a trailing word and "
                "a leading artifact on two separate lines. "
                "The Warden watches as you cleanse them both."
            ),
            "instruction": "Delete 'ARTIFACT ' from line start with d^ and 'NOISE' from line end with daw.",
            "initial_text": (
                "ARTIFACT clean_spell_name\n"
                "cast target with NOISE"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "clean_spell_name\n"
                "cast target with"
            ),
            "required_motions": ["dw", "daw"],
            "required_sequence": None,
            "par": 7,
            "hints": [
                "On line 1, dw deletes from cursor to next word start, removing 'ARTIFACT '.",
                "Then move to line 2 and find 'NOISE' — daw deletes the word and its space.",
                "dw on 'ARTIFACT', then j to line 2, then find NOISE with w/f, then daw.",
            ],
        },
    ],
}
