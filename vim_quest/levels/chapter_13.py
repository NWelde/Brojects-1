# chapter_13.py
"""Chapter 13: Mark Temples — marks and jumps."""

CHAPTER = {
    "number": 13,
    "title": "Mark Temples",
    "location": "The Waypoint Shrines",
    "motions_taught": ["m{a}", "'{a}", "`{a}", "''", "``"],
    "story_intro": (
        "The Waypoint Shrines dot the landscape — small stone markers that seem "
        "ordinary until you understand their purpose. The Shrine Keeper, a navigator "
        "who moves between shrines in an instant, explains: 'Marks let you plant a "
        "flag in the text and return to it later — instantly, no matter how far you "
        "have traveled. m followed by a lowercase letter sets a mark at the cursor "
        "position. Then, at any time, you can jump back: ' (apostrophe) + letter "
        "jumps to the START of the marked line. ` (backtick) + letter jumps to the "
        "EXACT cursor position of the mark. And '' (double apostrophe) or `` (double "
        "backtick) jump back to where you WERE before your last jump — the return "
        "mark, automatically set by Vim. Marks are memory. Use them.'"
    ),
    "story_outro": (
        "The Shrine Keeper places a small token in your palm. 'You can now mark any "
        "point in the text and return to it without hesitation,' they say. 'This is "
        "the art of the long-range editor — working across large files with precision. "
        "The Storage Halls await you next. There, you will learn that Vim stores not "
        "just the last thing you yanked, but many things at once — in registers. ''"
    ),
    "lesson_summary": (
        "m{a} sets mark 'a' at current cursor position. "
        "'{a} jumps to the start of the line containing mark 'a'. "
        "`{a} jumps to the exact position of mark 'a'. "
        "'' and `` jump back to the position before the last jump."
    ),
    "boss_dialogue": (
        "Vimicus: 'Marks shine in large files. Set mark a at your working position, "
        "go explore the file, then `a returns you exactly. And '' is your automatic "
        "return ticket — press it after any jump to go right back where you were.'"
    ),
    "challenges": [
        {
            "id": "c13_01",
            "type": "MovementChallenge",
            "story": (
                "The shrine keeper shows a large ritual document. You must mark "
                "a position at the top, travel far below, then return instantly."
            ),
            "instruction": "Set mark 'a' at line 1, navigate to line 5, then use `a to return to exact position.",
            "initial_text": (
                "MARK_THIS_SPOT: shrine_alpha\n"
                "passage text...\n"
                "passage text...\n"
                "passage text...\n"
                "distant location -- go here first"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (0, 0),
            "target_text": None,
            "required_motions": ["m", "`"],
            "required_sequence": ["ma", "G", "`a"],
            "par": 5,
            "hints": [
                "Type ma to set mark 'a' at the current position.",
                "Then press G to jump to the last line.",
                "Then type `a (backtick + a) to jump back to the exact mark position.",
            ],
        },
        {
            "id": "c13_02",
            "type": "MovementChallenge",
            "story": (
                "Two important waypoints exist in the shrine document. "
                "Set marks at both, then navigate between them instantly."
            ),
            "instruction": "Set mark 'a' at 'WAYPOINT_A', mark 'b' at 'WAYPOINT_B', then jump to `a.",
            "initial_text": (
                "WAYPOINT_A: northern shrine\n"
                "neutral territory\n"
                "neutral territory\n"
                "WAYPOINT_B: southern shrine\n"
                "neutral territory"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (0, 0),
            "target_text": None,
            "required_motions": ["m", "`", "'"],
            "required_sequence": ["ma", "3j", "mb", "`a"],
            "par": 7,
            "hints": [
                "ma sets mark 'a' on line 1. Navigate to line 4 with 3j.",
                "mb sets mark 'b' on line 4.",
                "Then `a jumps back to mark 'a' on line 1.",
            ],
        },
        {
            "id": "c13_03",
            "type": "MovementChallenge",
            "story": (
                "The keeper demonstrates the automatic jump mark. "
                "'After any jump, '' returns you to where you were,' it says. "
                "'Use G to jump down, then '' to return.'"
            ),
            "instruction": "From line 1, press G to jump to the end, then use '' to return to line 1.",
            "initial_text": (
                "START: you begin here\n"
                "middle content\n"
                "middle content\n"
                "middle content\n"
                "END: the bottom"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (0, 0),
            "target_text": None,
            "required_motions": ["G", "''"],
            "required_sequence": ["G", "''"],
            "par": 3,
            "hints": [
                "G jumps to the last line. Vim automatically sets the jump mark.",
                "After G, type '' (two apostrophes) to return to where you were.",
                "G then '' — jump to end, then jump back.",
            ],
        },
        {
            "id": "c13_04",
            "type": "MovementChallenge",
            "story": (
                "The final shrine challenge: a large ritual text with a key phrase "
                "buried in the middle. Mark it, verify a detail at the bottom, "
                "then return to the mark to make a change."
            ),
            "instruction": "Set mark 't' on the TARGET line, go to the last line, then use `t to return.",
            "initial_text": (
                "ritual preamble line 1\n"
                "ritual preamble line 2\n"
                "TARGET: edit_this_line_later\n"
                "ritual postamble line 4\n"
                "ritual postamble line 5\n"
                "ritual postamble line 6\n"
                "REFERENCE: check_this_value = 42"
            ),
            "initial_cursor": (2, 0),
            "target_cursor": (2, 0),
            "target_text": None,
            "required_motions": ["m", "`"],
            "required_sequence": ["mt", "G", "`t"],
            "par": 5,
            "hints": [
                "Start on line 3 (TARGET line) and type mt to set mark 't'.",
                "Press G to jump to the reference at the bottom.",
                "Type `t to jump back to the exact position of mark 't'.",
            ],
        },
    ],
}
