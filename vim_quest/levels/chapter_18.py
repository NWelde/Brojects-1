# chapter_18.py
"""Chapter 18: Window Wizardry — window and split management."""

CHAPTER = {
    "number": 18,
    "title": "Window Wizardry",
    "location": "The Split Realms",
    "motions_taught": ["Ctrl-w s", "Ctrl-w v", "Ctrl-w h/j/k/l", "Ctrl-w c"],
    "story_intro": (
        "The Split Realms are a dimension where reality itself is divided — "
        "multiple views of different scrolls exist simultaneously, side by side "
        "and stacked above one another. The Realm Architect, a figure who seems "
        "to exist in multiple places at once, addresses you: 'In Vim, a window "
        "is a view into a buffer. You can have many windows open at once. "
        "Ctrl-w s splits the current window horizontally — the same file appears "
        "in both halves. Ctrl-w v splits vertically. Ctrl-w h, j, k, l navigate "
        "between windows — left, down, up, right respectively. Ctrl-w c closes "
        "the current window. In the Split Realms, you see two things at once, "
        "compare them, copy between them. The game simulates this for you now — "
        "watch how the realm divides, and learn to move between the views.'"
    ),
    "story_outro": (
        "The Realm Architect closes the split, merging the views into one. "
        "'Window management is the art of context,' they say. 'See two files at "
        "once, copy from one to the other, compare side by side. These skills "
        "grow in importance as files grow in size. Onward now — the Command "
        "Spire looms ahead. The ex command line awaits. It is the command line "
        "within the editor — where true power lives.'"
    ),
    "lesson_summary": (
        "Ctrl-w s = horizontal split. Ctrl-w v = vertical split. "
        "Ctrl-w h/j/k/l = navigate to window left/down/up/right. "
        "Ctrl-w c = close current window. Ctrl-w w = cycle to next window."
    ),
    "boss_dialogue": (
        "Vimicus: 'Splits let you see two parts of a codebase simultaneously. "
        "Open a function definition in one split and its usage in another. "
        "Ctrl-w movements become second nature quickly — treat them like hjkl "
        "but for navigating between whole windows.'"
    ),
    "challenges": [
        {
            "id": "c18_01",
            "type": "FreeformChallenge",
            "story": (
                "The Realm Architect shows you the basic split. "
                "The screen divides. 'Move to the lower window,' they say."
            ),
            "instruction": "After the horizontal split is created (Ctrl-w s), use Ctrl-w j to move to the lower window.",
            "initial_text": (
                "=== UPPER WINDOW ===\n"
                "You start here.\n"
                "Navigate to the lower window."
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": None,
            "required_motions": ["Ctrl-w"],
            "required_sequence": ["Ctrl-w s", "Ctrl-w j"],
            "par": 4,
            "hints": [
                "Ctrl-w s creates a horizontal split, showing the same buffer twice.",
                "After splitting, you are in the upper window.",
                "Ctrl-w j moves focus to the window below.",
            ],
        },
        {
            "id": "c18_02",
            "type": "FreeformChallenge",
            "story": (
                "The Architect divides the realm vertically. Two scrolls sit "
                "side by side. 'The reference is on the left. Work on the right,' "
                "the Architect instructs."
            ),
            "instruction": "Use Ctrl-w v to create a vertical split, then Ctrl-w l to move to the right window.",
            "initial_text": (
                "reference_scroll:\n"
                "  function: cast_spell\n"
                "  args: target, power\n"
                "  returns: SpellResult"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": None,
            "required_motions": ["Ctrl-w"],
            "required_sequence": ["Ctrl-w v", "Ctrl-w l"],
            "par": 4,
            "hints": [
                "Ctrl-w v creates a vertical split — the window divides left and right.",
                "After splitting you stay in the left window.",
                "Ctrl-w l moves to the right window.",
            ],
        },
        {
            "id": "c18_03",
            "type": "FreeformChallenge",
            "story": (
                "The final Split Realm trial: multiple windows open, and you must "
                "navigate between them and close the unneeded one. "
                "The Architect watches to see if you can manage the realm."
            ),
            "instruction": "Navigate to the lower window with Ctrl-w j, then close it with Ctrl-w c.",
            "initial_text": (
                "=== MAIN WINDOW ===\n"
                "This window should remain open.\n"
                "\n"
                "=== SECONDARY WINDOW (lower) ===\n"
                "This window should be closed."
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": None,
            "required_motions": ["Ctrl-w"],
            "required_sequence": ["Ctrl-w j", "Ctrl-w c"],
            "par": 4,
            "hints": [
                "Ctrl-w j moves focus to the lower split window.",
                "Once in the lower window, Ctrl-w c closes it.",
                "Ctrl-w j then Ctrl-w c — navigate then close.",
            ],
        },
    ],
}
