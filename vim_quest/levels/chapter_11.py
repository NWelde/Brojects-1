# chapter_11.py
"""Chapter 11: Visual Arts — visual mode."""

CHAPTER = {
    "number": 11,
    "title": "Visual Arts",
    "location": "The Visual Gallery",
    "motions_taught": ["v", "V", "Ctrl-V", "gv", "d (visual)", "y (visual)", "c (visual)", "> (visual)", "< (visual)"],
    "story_intro": (
        "The Visual Gallery is an artist's studio where text is treated as form — "
        "selectable, shapeable, operable as a unit. The Curator, who wears robes "
        "painted with highlighted regions, explains: 'Normal mode operators like "
        "d and y need motions to define their range. But visual mode lets you SEE "
        "the selection before you act on it. v enters character-wise visual mode — "
        "select character by character. V enters line-wise visual mode — select "
        "whole lines. Ctrl-V enters block visual mode — select rectangular blocks. "
        "Then you apply an operator: d to delete, y to yank, c to change, > to "
        "indent, < to unindent. gv reselects your last visual selection. "
        "In the gallery, seeing IS understanding.'"
    ),
    "story_outro": (
        "The Curator hangs your completed work on the gallery wall. 'Visual mode "
        "is the bridge between movement and action,' they say. 'It makes your "
        "intentions visible before you commit. But text has structure beyond "
        "characters and lines — it has objects. The Object Temple teaches text "
        "objects, the grammar of structure. Enter now.'"
    ),
    "lesson_summary": (
        "v = character visual mode. V = line visual mode. Ctrl-V = block visual mode. "
        "After selecting: d = delete selection, y = yank selection, c = change selection. "
        "> = indent selection, < = unindent. gv = reselect last visual area."
    ),
    "boss_dialogue": (
        "Vimicus: 'Visual mode is for when you need to SEE what you will operate on. "
        "But a true master often skips visual mode — diw is faster than v+e+d. "
        "Use visual when the selection is irregular or when you need to verify it.'"
    ),
    "challenges": [
        {
            "id": "c11_01",
            "type": "EditChallenge",
            "story": (
                "A passage of text contains a corrupted phrase in the middle. "
                "The Curator says, 'Select it visually and delete it cleanly.'"
            ),
            "instruction": "Use v to visually select 'corrupted phrase' then d to delete it.",
            "initial_text": "The ancient scroll contains a corrupted phrase that must go.",
            "initial_cursor": (0, 30),
            "target_cursor": None,
            "target_text": "The ancient scroll contains a that must go.",
            "required_motions": ["v"],
            "required_sequence": None,
            "par": 8,
            "hints": [
                "v enters character-wise visual mode. Move to extend the selection.",
                "Press v on 'c' of 'corrupted', then w w to select two words, then d.",
                "v then w w then d removes the selected text.",
            ],
        },
        {
            "id": "c11_02",
            "type": "EditChallenge",
            "story": (
                "Three lines of corrupted gallery notes must be removed as a unit. "
                "'Select the lines visually,' the Curator instructs. 'V selects whole lines.'"
            ),
            "instruction": "Use V to select 3 lines then d to delete them.",
            "initial_text": (
                "Gallery Note 1: authentic\n"
                "CORRUPTED_LINE_A\n"
                "CORRUPTED_LINE_B\n"
                "CORRUPTED_LINE_C\n"
                "Gallery Note 5: authentic"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "Gallery Note 1: authentic\n"
                "Gallery Note 5: authentic"
            ),
            "required_motions": ["V"],
            "required_sequence": None,
            "par": 5,
            "hints": [
                "V enters line-wise visual mode — selects entire lines.",
                "Press V on line 2, then 2j to extend selection down 2 more lines.",
                "V then 2j then d deletes all three corrupted lines.",
            ],
        },
        {
            "id": "c11_03",
            "type": "EditChallenge",
            "story": (
                "A column of code identifiers needs to be indented by one level. "
                "The Curator shows the block: 'Shift them all right together.'"
            ),
            "instruction": "Use V to select all 3 function lines then > to indent them.",
            "initial_text": (
                "class SpellCaster:\n"
                "def cast(self):\n"
                "def aim(self):\n"
                "def release(self):\n"
                "    pass"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "class SpellCaster:\n"
                "    def cast(self):\n"
                "    def aim(self):\n"
                "    def release(self):\n"
                "    pass"
            ),
            "required_motions": ["V", ">"],
            "required_sequence": None,
            "par": 6,
            "hints": [
                "V then 2j selects lines 2, 3, and 4.",
                "After selecting with V, press > to indent the selection.",
                "V 2j > — select three lines then indent.",
            ],
        },
        {
            "id": "c11_04",
            "type": "EditChallenge",
            "story": (
                "The gallery has a block of text that needs to be replaced entirely. "
                "The Curator taps the selection: 'Visually select and change it.'"
            ),
            "instruction": "Use V to select lines 2-3 then c to change them to a single replacement line.",
            "initial_text": (
                "exhibit: The Awakening\n"
                "status: PENDING_REVIEW\n"
                "reviewed_by: UNKNOWN\n"
                "exhibit: The Mastery"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "exhibit: The Awakening\n"
                "status: APPROVED reviewed_by: Curator\n"
                "exhibit: The Mastery"
            ),
            "required_motions": ["V", "c"],
            "required_sequence": None,
            "par": 40,
            "hints": [
                "V selects the current line. j extends selection to the next line.",
                "V then j selects both status lines. Then c replaces them.",
                "V j c then type the replacement line then Escape.",
            ],
        },
        {
            "id": "c11_05",
            "type": "EditChallenge",
            "story": (
                "The final gallery exhibit: a block of aligned data where each line "
                "needs a prefix added. Ctrl-V selects a block, I inserts before it."
            ),
            "instruction": "Use Ctrl-V block selection on column 0 of lines 1-3, then I to insert '> ' prefix.",
            "initial_text": (
                "item_one = 1\n"
                "item_two = 2\n"
                "item_three = 3"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "> item_one = 1\n"
                "> item_two = 2\n"
                "> item_three = 3"
            ),
            "required_motions": ["Ctrl-V", "I"],
            "required_sequence": None,
            "par": 9,
            "hints": [
                "Ctrl-V enters block visual mode — selects a rectangle of text.",
                "Ctrl-V then 2j selects column 0 on all 3 lines.",
                "Then I (capital i) enters insert mode at the block start. Type '> ' then Escape.",
            ],
        },
    ],
}
