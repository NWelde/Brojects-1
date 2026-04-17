# chapter_09.py
"""Chapter 9: Yank & Paste — copy and paste."""

CHAPTER = {
    "number": 9,
    "title": "Yank & Paste",
    "location": "The Scroll Repository",
    "motions_taught": ["yy", "yw", "yiw", "y$", "p", "P"],
    "story_intro": (
        "The Scroll Repository is a vast archive where every word ever written is "
        "preserved and can be recalled. The Librarian, a meticulous archivist who "
        "speaks softly but carries an immense catalog, greets you: 'Deletion moves "
        "text into a register. But yank — y — copies it WITHOUT removing it. "
        "yy yanks an entire line. yw yanks a word forward. yiw yanks the inner word. "
        "y$ yanks from cursor to line end. And then p pastes AFTER the cursor — "
        "after the character, or on the line below for line yanks. P pastes BEFORE. "
        "In this repository, text is never truly gone — it is merely stored, waiting "
        "to be placed exactly where it is needed.'"
    ),
    "story_outro": (
        "The Librarian stamps your archive card. 'You understand the flow of text "
        "now,' it says. 'Copy, preserve, recall. These are the arts of the repository. "
        "But sometimes you must repeat an action many times — for that, the Echo "
        "Chamber teaches you the power of counts. A single command multiplied.'"
    ),
    "lesson_summary": (
        "yy = yank (copy) current line. yw = yank word forward. "
        "yiw = yank inner word. y$ = yank to end of line. "
        "p = paste after cursor (line yanks paste below current line). "
        "P = paste before cursor (line yanks paste above current line)."
    ),
    "boss_dialogue": (
        "Vimicus: 'Yank and paste are the backbone of refactoring. yiw followed by "
        "p elsewhere duplicates a word anywhere. yy then p duplicates a line instantly. "
        "And the yanked text stays in the register until you yank again.'"
    ),
    "challenges": [
        {
            "id": "c09_01",
            "type": "EditChallenge",
            "story": (
                "Two scrolls need the same header. The Librarian shows you the first: "
                "'Copy the header line and paste it below.'"
            ),
            "instruction": "Use yy then p to duplicate the header line.",
            "initial_text": (
                "=== SCROLL HEADER ===\n"
                "content line one\n"
                "content line two"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "=== SCROLL HEADER ===\n"
                "=== SCROLL HEADER ===\n"
                "content line one\n"
                "content line two"
            ),
            "required_motions": ["yy", "p"],
            "required_sequence": None,
            "par": 3,
            "hints": [
                "yy yanks the entire current line into the register.",
                "After yy, press p to paste the line below the current position.",
                "yy then p duplicates the line — two keystrokes total.",
            ],
        },
        {
            "id": "c09_02",
            "type": "EditChallenge",
            "story": (
                "A spell formula needs its key ingredient repeated at the end. "
                "'Copy the word in place,' the Librarian says, 'and place it at the end.'"
            ),
            "instruction": "Use yiw on 'mana' then navigate to line end and paste with p.",
            "initial_text": "combine mana with crystal to create ",
            "initial_cursor": (0, 8),
            "target_cursor": None,
            "target_text": "combine mana with crystal to create mana",
            "required_motions": ["yiw", "p"],
            "required_sequence": None,
            "par": 6,
            "hints": [
                "yiw yanks the word under the cursor without moving.",
                "After yiw, use $ to go to line end, then p to paste.",
                "yiw then $ then p — cursor on 'mana', yank, jump to end, paste.",
            ],
        },
        {
            "id": "c09_03",
            "type": "EditChallenge",
            "story": (
                "A configuration block needs to be cloned and placed above a marker. "
                "The Librarian says: 'P pastes before. Use it here.'"
            ),
            "instruction": "Use yy to yank the config line, navigate to the marker line, then use P to paste above it.",
            "initial_text": (
                "# Config block\n"
                "timeout = 30\n"
                "# INSERT_ABOVE_HERE\n"
                "retry = 3"
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "# Config block\n"
                "timeout = 30\n"
                "timeout = 30\n"
                "# INSERT_ABOVE_HERE\n"
                "retry = 3"
            ),
            "required_motions": ["yy", "P"],
            "required_sequence": None,
            "par": 5,
            "hints": [
                "yy on the 'timeout = 30' line yanks it.",
                "Then move down to the marker line with j.",
                "P pastes the yanked line ABOVE the current line.",
            ],
        },
        {
            "id": "c09_04",
            "type": "EditChallenge",
            "story": (
                "The final repository test: a template with placeholders. "
                "Yank a value and paste it into multiple placeholder positions."
            ),
            "instruction": "Yank 'GUARDIAN' with yiw and paste it to replace the underscore placeholder at line end.",
            "initial_text": (
                "name: GUARDIAN\n"
                "title: The _"
            ),
            "initial_cursor": (0, 6),
            "target_cursor": None,
            "target_text": (
                "name: GUARDIAN\n"
                "title: The GUARDIAN"
            ),
            "required_motions": ["yiw", "p"],
            "required_sequence": None,
            "par": 8,
            "hints": [
                "Place cursor on 'GUARDIAN' and use yiw to yank the word.",
                "Then navigate to line 2 and position on the '_' placeholder.",
                "With cursor on '_', press x to delete it, then P to paste before the cursor position — or use R to replace.",
            ],
        },
    ],
}
