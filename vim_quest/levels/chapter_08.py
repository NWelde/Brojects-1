# chapter_08.py
"""Chapter 8: Change Spells — change operations."""

CHAPTER = {
    "number": 8,
    "title": "Change Spells",
    "location": "The Alchemy Tower",
    "motions_taught": ["cc", "C", "cw", "ciw", "ci\"", "ca(", "caw"],
    "story_intro": (
        "The Alchemy Tower smells of transformation — the air itself shimmers with "
        "the potential of words becoming other words. The Alchemist, a mercurial "
        "figure who seems to be a different person each time you look, explains: "
        "'Deletion removes. Change transforms. c is like d but it drops you directly "
        "into Insert mode after deleting — you remove and replace in one fluid motion. "
        "cc changes the entire line. C changes from cursor to line end. cw changes "
        "the word forward. ciw changes the inner word — whatever your cursor touches. "
        "ci\" changes what is inside quotes. ca( changes a whole parenthesized group "
        "including the parens. caw changes a word and its surrounding space. "
        "These are not deletion — these are transmutation.'"
    ),
    "story_outro": (
        "The Alchemist nods as the final transformation completes. 'You have learned "
        "the most important lesson,' they say, 'that change is not two steps — delete, "
        "then insert — but one. c binds them into a single intention. Next, you will "
        "learn to preserve what you change in the Scroll Repository — copy and paste "
        "await. Go now, young alchemist.'"
    ),
    "lesson_summary": (
        "c = change operator (like d but enters Insert mode after). "
        "cc = change whole line. C = change to end of line. "
        "cw = change word. ciw = change inner word. caw = change word + space. "
        "ci\" = change inside double quotes. ca( = change inside parens including parens."
    ),
    "boss_dialogue": (
        "Vimicus: 'The change operator is one of Vim's greatest gifts. ciw replaces "
        "a word regardless of cursor position within it. ci\" replaces quoted content "
        "perfectly. These are not shortcuts — they are precision instruments.'"
    ),
    "challenges": [
        {
            "id": "c08_01",
            "type": "EditChallenge",
            "story": (
                "A spell name was incorrectly transcribed. "
                "The Alchemist taps the wrong word: 'Transform it.'"
            ),
            "instruction": "Use ciw to change 'wrong' to 'correct' (cursor is on 'wrong').",
            "initial_text": "The wrong spell will fail",
            "initial_cursor": (0, 4),
            "target_cursor": None,
            "target_text": "The correct spell will fail",
            "required_motions": ["ciw"],
            "required_sequence": None,
            "par": 10,
            "hints": [
                "ciw deletes the inner word and enters Insert mode.",
                "With cursor on 'wrong', type ciw then type 'correct'.",
                "ciw<correct><Esc> — the word is replaced.",
            ],
        },
        {
            "id": "c08_02",
            "type": "EditChallenge",
            "story": (
                "A function argument is wrong. The Alchemist points at the parentheses: "
                "'Change everything inside them. Leave the parens.'"
            ),
            "instruction": "Use ci( to change the argument inside the parentheses to 'true_target'.",
            "initial_text": "fire_spell(wrong_target)",
            "initial_cursor": (0, 11),
            "target_cursor": None,
            "target_text": "fire_spell(true_target)",
            "required_motions": ["ci("],
            "required_sequence": None,
            "par": 14,
            "hints": [
                "ci( changes everything inside the nearest parentheses.",
                "Cursor can be anywhere inside or on the parentheses.",
                "ci( then type 'true_target' then Escape.",
            ],
        },
        {
            "id": "c08_03",
            "type": "EditChallenge",
            "story": (
                "A string literal holds the wrong configuration value. "
                "'The quotes stay,' the Alchemist says. 'Only the content changes.'"
            ),
            "instruction": "Use ci\" to change the string content from 'old_config' to 'vim_config'.",
            "initial_text": 'mode = "old_config"',
            "initial_cursor": (0, 8),
            "target_cursor": None,
            "target_text": 'mode = "vim_config"',
            "required_motions": ['ci"'],
            "required_sequence": None,
            "par": 13,
            "hints": [
                'ci" changes everything inside the nearest double quotes.',
                'With cursor inside the quotes, type ci" then the new value.',
                'ci"vim_config<Esc> replaces the string content.',
            ],
        },
        {
            "id": "c08_04",
            "type": "EditChallenge",
            "story": (
                "An entire incantation line was corrupted and must be rewritten. "
                "The Alchemist sweeps their arm across the whole line: 'All of it.'"
            ),
            "instruction": "Use cc to replace the entire corrupted line with 'INVOKE healing_wave(all)'.",
            "initial_text": (
                "# Healing sequence\n"
                "XXXXXXXXXXX_CORRUPTED_LINE_XXXXXXXXXXX\n"
                "# End sequence"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "# Healing sequence\n"
                "INVOKE healing_wave(all)\n"
                "# End sequence"
            ),
            "required_motions": ["cc"],
            "required_sequence": None,
            "par": 28,
            "hints": [
                "cc deletes the entire current line and enters Insert mode.",
                "Position on the corrupted line, press cc, then type the replacement.",
                "cc then 'INVOKE healing_wave(all)' then Escape.",
            ],
        },
        {
            "id": "c08_05",
            "type": "EditChallenge",
            "story": (
                "The final alchemical test: a line that's correct up to a point, "
                "then deteriorates. 'Change from cursor to line end,' the Alchemist says."
            ),
            "instruction": "Use C to change from the cursor position to 'storm(radius=5, damage=50)'.",
            "initial_text": "cast_spell = invoke_BROKEN_AFTER_HERE",
            "initial_cursor": (0, 13),
            "target_cursor": None,
            "target_text": "cast_spell = storm(radius=5, damage=50)",
            "required_motions": ["C"],
            "required_sequence": None,
            "par": 28,
            "hints": [
                "C changes from the cursor position to the end of the line.",
                "Position cursor on 'i' of 'invoke_BROKEN_AFTER_HERE' and press C.",
                "C then type 'storm(radius=5, damage=50)' then Escape.",
            ],
        },
    ],
}
