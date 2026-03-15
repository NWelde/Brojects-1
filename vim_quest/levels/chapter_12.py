# chapter_12.py
"""Chapter 12: Text Objects — structured text selection."""

CHAPTER = {
    "number": 12,
    "title": "Text Objects",
    "location": "The Object Temple",
    "motions_taught": ["iw", "aw", 'i"', 'a"', "i'", "a'", "i(", "a(", "i[", "a[", "i{", "a{", "ip", "ap"],
    "story_intro": (
        "The Object Temple is carved in the shape of nested brackets, parentheses, "
        "and quotes — a monument to structure. The Temple Keeper, who speaks in "
        "precise grammatical units, addresses you: 'Text objects are the grammar "
        "of Vim. Rather than defining selections by character count, you name the "
        "STRUCTURE you want to operate on. iw is inner word — the word itself. "
        "aw is a word — includes surrounding whitespace. i\" is inside double quotes. "
        "a\" includes the quotes themselves. i( and a( work with parentheses. "
        "i[ and a[ with brackets. i{ and a{ with curly braces. ip is inner paragraph. "
        "Combine any of these with d, y, c, or v — and you speak in structures, "
        "not character positions. This is the language of the Temple.'"
    ),
    "story_outro": (
        "The Temple Keeper bows deeply as you complete the final trial. "
        "'You now speak the grammar of text objects,' they say. 'di( deletes a "
        "function's arguments. ci{ rewrites a block body. These are thoughts, "
        "not keystrokes. The Waypoint Shrines lie ahead — where marks allow you "
        "to bookmark positions and return to them across the buffer. Travel well.'"
    ),
    "lesson_summary": (
        "Text objects follow operators: d/c/y/v + text_object. "
        "i = inner (excludes delimiters). a = around (includes delimiters). "
        "iw/aw = word. i\"/a\" = double quotes. i'/a' = single quotes. "
        "i(/a( = parentheses. i[/a[ = brackets. i{/a{ = braces. ip/ap = paragraph."
    ),
    "boss_dialogue": (
        "Vimicus: 'Text objects are Vim's secret language. ci( rewrites a function's "
        "arguments without touching the parens. di{ clears a block body. "
        "The cursor can be ANYWHERE inside the object — you do not need to be at the start.'"
    ),
    "challenges": [
        {
            "id": "c12_01",
            "type": "EditChallenge",
            "story": (
                "A function call has a wrong argument. The cursor is deep inside "
                "the argument. The Keeper says, 'Change the whole argument block.'"
            ),
            "instruction": "Use ci( to change the arguments of the function call to 'player, spell_id=42'.",
            "initial_text": "cast_spell(enemy, spell_id=0)",
            "initial_cursor": (0, 15),
            "target_cursor": None,
            "target_text": "cast_spell(player, spell_id=42)",
            "required_motions": ["ci("],
            "required_sequence": None,
            "par": 22,
            "hints": [
                "ci( changes everything inside the nearest parentheses.",
                "Cursor can be anywhere inside the parens — type ci( to select and enter Insert.",
                "ci( then 'player, spell_id=42' then Escape.",
            ],
        },
        {
            "id": "c12_02",
            "type": "EditChallenge",
            "story": (
                "A string literal holds an outdated path. The Keeper points: "
                "'Change the string content. Leave the quotes intact.'"
            ),
            "instruction": "Use ci\" to change the file path string to '/var/vim/config.vim'.",
            "initial_text": 'load_config("/etc/old_path/config.ini")',
            "initial_cursor": (0, 20),
            "target_cursor": None,
            "target_text": 'load_config("/var/vim/config.vim")',
            "required_motions": ['ci"'],
            "required_sequence": None,
            "par": 22,
            "hints": [
                'ci" changes everything inside the nearest double quotes.',
                'Place cursor anywhere inside the string and type ci".',
                'ci" then /var/vim/config.vim then Escape.',
            ],
        },
        {
            "id": "c12_03",
            "type": "EditChallenge",
            "story": (
                "A list literal in the spell registry has stale entries. "
                "'Clear the brackets entirely,' the Keeper commands, "
                "'but keep the brackets themselves.'"
            ),
            "instruction": "Use di[ to delete all items inside the list brackets.",
            "initial_text": "spell_list = [fireball, icebolt, corrupted_entry, lightning]",
            "initial_cursor": (0, 30),
            "target_cursor": None,
            "target_text": "spell_list = []",
            "required_motions": ["di["],
            "required_sequence": None,
            "par": 3,
            "hints": [
                "di[ deletes everything inside the nearest square brackets.",
                "The cursor can be inside the brackets — type di[ to delete contents.",
                "d + i + [ removes the list contents, leaving the empty brackets.",
            ],
        },
        {
            "id": "c12_04",
            "type": "EditChallenge",
            "story": (
                "A class method body is completely wrong and must be replaced. "
                "The cursor is inside the curly braces of the method body."
            ),
            "instruction": "Use ci{ to replace the function body with 'return self.mana > 0'.",
            "initial_text": (
                "def can_cast(self) {\n"
                "    return False  # WRONG\n"
                "}"
            ),
            "initial_cursor": (1, 4),
            "target_cursor": None,
            "target_text": (
                "def can_cast(self) {\n"
                "    return self.mana > 0\n"
                "}"
            ),
            "required_motions": ["ci{"],
            "required_sequence": None,
            "par": 24,
            "hints": [
                "ci{ changes everything inside the nearest curly braces.",
                "Position cursor inside the braces and type ci{.",
                "ci{ then press Enter, type 'return self.mana > 0', then Escape.",
            ],
        },
        {
            "id": "c12_05",
            "type": "EditChallenge",
            "story": (
                "The final temple trial: a paragraph of corrupted lore must be "
                "replaced wholesale. The Keeper gestures at the paragraph: "
                "'ip selects the inner paragraph. Use it with c.'"
            ),
            "instruction": "Use cip to replace the entire middle paragraph with 'The lore is restored.'",
            "initial_text": (
                "Paragraph one: The temple stands eternal.\n"
                "\n"
                "CORRUPTED LORE: xXxXxXx invalid data xXxXxXx\n"
                "MORE CORRUPTION: the records were tampered.\n"
                "\n"
                "Paragraph three: The seeker prevails."
            ),
            "initial_cursor": (2, 0),
            "target_cursor": None,
            "target_text": (
                "Paragraph one: The temple stands eternal.\n"
                "\n"
                "The lore is restored.\n"
                "\n"
                "Paragraph three: The seeker prevails."
            ),
            "required_motions": ["cip"],
            "required_sequence": None,
            "par": 24,
            "hints": [
                "ip selects the inner paragraph (text between blank lines).",
                "cip changes the entire paragraph your cursor is in.",
                "Place cursor in the corrupted paragraph, type cip, then type the replacement.",
            ],
        },
    ],
}
