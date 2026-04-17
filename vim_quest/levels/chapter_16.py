# chapter_16.py
"""Chapter 16: Replace Realm — replace mode commands."""

CHAPTER = {
    "number": 16,
    "title": "Replace Realm",
    "location": "The Substitution Sanctum",
    "motions_taught": ["r{char}", "R"],
    "story_intro": (
        "The Substitution Sanctum is a quiet place — almost ceremonial. The Sanctum "
        "Warden, who speaks in measured tones, introduces the art of replacement: "
        "'Sometimes you do not wish to delete and then insert. You wish to overwrite — "
        "to replace exactly what is there with exactly what should be there. "
        "r followed by a character replaces the single character under the cursor "
        "with the new character, then returns to Normal mode immediately. "
        "Capital R enters Replace mode — you type over existing characters one by "
        "one, overwriting them as you go, until you press Escape. These are scalpel "
        "operations. Precise. Surgical. When you know exactly what is wrong and "
        "exactly what it should be, r is the fastest path.'"
    ),
    "story_outro": (
        "The Warden returns your stylus. 'You have learned replacement,' they say. "
        "'r for a single character, R for a run of characters. No delete, no insert "
        "— just transformation in place. The Temporal Shrine awaits you now. "
        "There, you will confront the most humbling of powers: undoing your own "
        "mistakes. Every editor needs it. Even masters.'"
    ),
    "lesson_summary": (
        "r{c} = replace the character under cursor with c, stay in Normal mode. "
        "R = enter Replace mode — type over characters until Escape. "
        "In Replace mode, Backspace restores the original character."
    ),
    "boss_dialogue": (
        "Vimicus: 'r is the most efficient single-character fix. One typo in a "
        "variable name? r fixes it in two keystrokes. R is for when you need to "
        "overwrite a sequence of known length — like updating a date or version string.'"
    ),
    "challenges": [
        {
            "id": "c16_01",
            "type": "EditChallenge",
            "story": (
                "A spell rune was carved incorrectly — one character is wrong. "
                "The Warden hands you a chisel: 'One stroke. No more.'"
            ),
            "instruction": "Use r to replace the wrong character 'q' in 'firqball' with 'e'.",
            "initial_text": "cast firqball on the enemy",
            "initial_cursor": (0, 7),
            "target_cursor": None,
            "target_text": "cast fireball on the enemy",
            "required_motions": ["r"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "r replaces the character under the cursor with the next key you press.",
                "Position cursor on 'q' and type re.",
                "r then e — two keystrokes, one character replaced, back in Normal mode.",
            ],
        },
        {
            "id": "c16_02",
            "type": "EditChallenge",
            "story": (
                "A version string in the grimoire has the wrong number. "
                "The Warden points: 'Three digits need updating. Use R to overtype them.'"
            ),
            "instruction": "Use R to overtype '1.0.0' with '2.5.1' in the version string.",
            "initial_text": "grimoire_version = \"v1.0.0\"",
            "initial_cursor": (0, 21),
            "target_cursor": None,
            "target_text": "grimoire_version = \"v2.5.1\"",
            "required_motions": ["R"],
            "required_sequence": None,
            "par": 7,
            "hints": [
                "R enters Replace mode — characters you type overwrite what is there.",
                "Position cursor on '1' and press R, then type '2.5.1'.",
                "R then 2.5.1 then Escape — the version is overwritten in place.",
            ],
        },
        {
            "id": "c16_03",
            "type": "EditChallenge",
            "story": (
                "The sanctum's final test: a multi-character corruption in a "
                "code identifier. The Warden says: 'Use r to fix each bad character "
                "precisely. No wholesale deletion needed.'"
            ),
            "instruction": "Use r to fix 'spXYl_cast' to 'spell_cast' (replace X with 'e', Y with 'l').",
            "initial_text": "def spXYl_cast(caster, target):",
            "initial_cursor": (0, 6),
            "target_cursor": None,
            "target_text": "def spell_cast(caster, target):",
            "required_motions": ["r"],
            "required_sequence": None,
            "par": 5,
            "hints": [
                "Position on 'X' and press re to replace with 'e'.",
                "Then move right with l to 'Y' and press rl to replace with 'l'.",
                "re l rl — fix both characters with r, moving between them with l.",
            ],
        },
    ],
}
