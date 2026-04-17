# chapter_10.py
"""Chapter 10: Count Amplifiers — using counts with motions."""

CHAPTER = {
    "number": 10,
    "title": "Count Amplifiers",
    "location": "The Echo Chamber",
    "motions_taught": ["[n]motion"],
    "story_intro": (
        "The Echo Chamber is a great domed hall where every sound repeats and "
        "amplifies. Text fills every surface, row upon row. The Echo Master, a "
        "figure who speaks in multiples, addresses you: 'You know individual motions. "
        "Now learn the multiplier. Any motion can be preceded by a number — 3w means "
        "move three words forward. 5j means move five lines down. 2dd means delete "
        "two lines. 4x means delete four characters. The number echoes your command "
        "and repeats it that many times. A master never presses w seven times when "
        "7w achieves the same in two keystrokes. Here, efficiency is not optional — "
        "it is the measure of your mastery.'"
    ),
    "story_outro": (
        "The Echo Master strikes the chamber wall, and the echoes gradually fade. "
        "'You understand now,' it says. 'A count before a motion is multiplication "
        "of intent. Every keystroke is precious — never press more than you must. "
        "The Visual Gallery awaits you — there you will learn to select, shape, and "
        "operate on regions of text with the visual mode arts.'"
    ),
    "lesson_summary": (
        "Precede any motion or operator with a count to repeat it. "
        "3w = move 3 words. 5j = move 5 lines down. "
        "2dd = delete 2 lines. 4x = delete 4 characters. "
        "Counts work with all motions: h, j, k, l, w, b, e, f, d, y, c..."
    ),
    "boss_dialogue": (
        "Vimicus: 'Count + motion is the first step toward true Vim fluency. "
        "When you see 8 words to cross, type 8w — not w eight times. "
        "The difference seems small, but across a lifetime of editing, it is vast.'"
    ),
    "challenges": [
        {
            "id": "c10_01",
            "type": "MovementChallenge",
            "story": (
                "Eight columns of runes stretch across the chamber floor. "
                "The Echo Master says, 'Cross them in a single echo.'"
            ),
            "instruction": "Use 8w to jump 8 words forward to 'destination'.",
            "initial_text": "start alpha beta gamma delta epsilon zeta eta destination",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 48),
            "target_text": None,
            "required_motions": ["w"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "Type a number before w to jump multiple words at once.",
                "8w moves forward 8 words in two keystrokes.",
                "Press 8 then w to reach 'destination'.",
            ],
        },
        {
            "id": "c10_02",
            "type": "MovementChallenge",
            "story": (
                "A tower of lines rises before you. The Echo Master points to line 6: "
                "'Descend in one echo. Do not step one at a time.'"
            ),
            "instruction": "Use 5j to move down 5 lines to the target.",
            "initial_text": (
                "Level 1: ground floor\n"
                "Level 2: first chamber\n"
                "Level 3: second chamber\n"
                "Level 4: third chamber\n"
                "Level 5: fourth chamber\n"
                "Level 6: DESTINATION -- you must reach here"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (5, 0),
            "target_text": None,
            "required_motions": ["j"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "Precede j with a count to move multiple lines at once.",
                "5j moves down 5 lines from line 1 to line 6.",
                "Type 5 then j.",
            ],
        },
        {
            "id": "c10_03",
            "type": "EditChallenge",
            "story": (
                "The chamber walls are carved with corrupt rune sequences. "
                "Four identical bad characters must be removed. "
                "The Echo Master says, 'One command. Four deletions.'"
            ),
            "instruction": "Use 4x to delete the four X characters from 'spellXXXXword'.",
            "initial_text": "incantation: spellXXXXword",
            "initial_cursor": (0, 18),
            "target_cursor": None,
            "target_text": "incantation: spellword",
            "required_motions": ["x"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "4x deletes 4 characters starting from the cursor position.",
                "Position cursor on the first X and type 4x.",
                "4 then x removes four characters in two keystrokes.",
            ],
        },
        {
            "id": "c10_04",
            "type": "EditChallenge",
            "story": (
                "Three lines of corrupted log data must be purged. "
                "The Echo Master smiles grimly: 'Three lines. One command.'"
            ),
            "instruction": "Use 3dd to delete 3 consecutive corrupt lines.",
            "initial_text": (
                "VALID: system check passed\n"
                "CORRUPT: xxxxxxxxxxxxxxx\n"
                "CORRUPT: xxxxxxxxxxxxxxx\n"
                "CORRUPT: xxxxxxxxxxxxxxx\n"
                "VALID: all systems go"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "VALID: system check passed\n"
                "VALID: all systems go"
            ),
            "required_motions": ["dd"],
            "required_sequence": None,
            "par": 3,
            "hints": [
                "Precede dd with a count to delete multiple lines at once.",
                "3dd deletes the current line and the next 2 lines.",
                "Position on the first CORRUPT line and type 3dd.",
            ],
        },
    ],
}
