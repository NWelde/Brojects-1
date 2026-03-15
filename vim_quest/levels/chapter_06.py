# chapter_06.py
"""Chapter 6: Insert Arts — insert mode entry points."""

CHAPTER = {
    "number": 6,
    "title": "Insert Arts",
    "location": "The Mage Academy",
    "motions_taught": ["i", "a", "o", "O", "I", "A"],
    "story_intro": (
        "The Mage Academy rises from the plains — a grand tower where the art of "
        "creation is taught. You have learned to navigate the text; now you will "
        "learn to change it. The Archmage, an elderly figure crackling with edit-energy, "
        "greets you at the gate: 'Navigation is half the battle. The other half is "
        "knowing WHERE to begin inserting. i places you in Insert mode BEFORE the "
        "cursor. a places you AFTER it — perfect for appending. o opens a new line "
        "BELOW and enters Insert. O opens above. I leaps to the line start before "
        "inserting. A leaps to the line end. Six doors into creation — learn them all, "
        "and you will never fumble your way into Insert mode again.'"
    ),
    "story_outro": (
        "The Archmage applauds. 'You have mastered the entry points of creation,' "
        "they say. 'i, a, o, O, I, A — each one positions you perfectly before the "
        "text flows from your fingers. But creation alone is incomplete without "
        "destruction. The Deletion Dungeon awaits — where you will learn to remove "
        "what should not be. Prepare yourself.'"
    ),
    "lesson_summary": (
        "i = insert before cursor. a = append after cursor. "
        "o = open new line below. O = open new line above. "
        "I = insert at line start. A = append at line end. "
        "Press Escape to return to Normal mode after inserting."
    ),
    "boss_dialogue": (
        "Vimicus: 'Choosing the right insert command is crucial. a after the last "
        "character, A at the line end, o for a new line — each saves repositioning. "
        "The difference between a master and a novice is knowing which door to use.'"
    ),
    "challenges": [
        {
            "id": "c06_01",
            "type": "EditChallenge",
            "story": (
                "A spell scroll is missing its closing word. "
                "The Archmage points: 'Append the word at the cursor's position.'"
            ),
            "instruction": "Use a to append ' complete' after the cursor (positioned on 'e' of 'incomplete').",
            "initial_text": "The spell is incomplete",
            "initial_cursor": (0, 21),
            "target_cursor": None,
            "target_text": "The spell is incomplete complete",
            "required_motions": ["a"],
            "required_sequence": None,
            "par": 10,
            "hints": [
                "Press a to enter Insert mode after the current cursor character.",
                "With cursor on the last 'e', press a then type ' complete'.",
                "a<space>complete<Esc> inserts after the cursor position.",
            ],
        },
        {
            "id": "c06_02",
            "type": "EditChallenge",
            "story": (
                "The academy register lacks a header line. "
                "'Add it above,' commands the Archmage. 'The text above is sacred space.'"
            ),
            "instruction": "Use O to open a new line above and type '# Mage Academy Register'.",
            "initial_text": (
                "student: Aric\n"
                "student: Bela\n"
                "student: Corin"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "# Mage Academy Register\n"
                "student: Aric\n"
                "student: Bela\n"
                "student: Corin"
            ),
            "required_motions": ["O"],
            "required_sequence": None,
            "par": 27,
            "hints": [
                "O opens a new line ABOVE the current line and enters Insert mode.",
                "Press O then type '# Mage Academy Register' then Escape.",
                "From line 1, O creates a blank line above and positions you there.",
            ],
        },
        {
            "id": "c06_03",
            "type": "EditChallenge",
            "story": (
                "A configuration file is missing its final option. "
                "'Append to the end of that line,' the Archmage instructs, "
                "'without moving character by character.'"
            ),
            "instruction": "Use A to append ' --verbose' to the end of the command line.",
            "initial_text": (
                "# Launch configuration\n"
                "command: run_spell_engine"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "# Launch configuration\n"
                "command: run_spell_engine --verbose"
            ),
            "required_motions": ["A"],
            "required_sequence": None,
            "par": 12,
            "hints": [
                "A jumps to the end of the line and enters Insert mode.",
                "With cursor anywhere on line 2, press A to go to the end.",
                "A then type ' --verbose' then Escape.",
            ],
        },
        {
            "id": "c06_04",
            "type": "EditChallenge",
            "story": (
                "The student roster needs a new entry after Bela. "
                "The Archmage nods: 'o opens below. Let the line flow naturally.'"
            ),
            "instruction": "Use o to open a new line after 'student: Bela' and type 'student: Dara'.",
            "initial_text": (
                "student: Aric\n"
                "student: Bela\n"
                "student: Corin"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "student: Aric\n"
                "student: Bela\n"
                "student: Dara\n"
                "student: Corin"
            ),
            "required_motions": ["o"],
            "required_sequence": None,
            "par": 16,
            "hints": [
                "o opens a new line BELOW the current line and enters Insert mode.",
                "Position on line 2 (Bela), then press o.",
                "o then type 'student: Dara' then Escape.",
            ],
        },
        {
            "id": "c06_05",
            "type": "EditChallenge",
            "story": (
                "A spell incantation is missing its prefix keyword. "
                "'I inserts at the very beginning of the line,' the Archmage says. "
                "'Use it to prepend the missing word.'"
            ),
            "instruction": "Use I to insert 'INVOKE ' at the start of the spell line.",
            "initial_text": (
                "# Spell casting order\n"
                "fireball(target, power=9)"
            ),
            "initial_cursor": (1, 10),
            "target_cursor": None,
            "target_text": (
                "# Spell casting order\n"
                "INVOKE fireball(target, power=9)"
            ),
            "required_motions": ["I"],
            "required_sequence": None,
            "par": 10,
            "hints": [
                "I jumps to the first non-blank character of the line and enters Insert mode.",
                "Cursor can be anywhere on line 2 — press I to jump to line start.",
                "I then type 'INVOKE ' then Escape.",
            ],
        },
    ],
}
