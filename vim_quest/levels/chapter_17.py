# chapter_17.py
"""Chapter 17: Undo Sanctum — undo and redo."""

CHAPTER = {
    "number": 17,
    "title": "Undo Sanctum",
    "location": "The Temporal Shrine",
    "motions_taught": ["u", "Ctrl-r", "U"],
    "story_intro": (
        "The Temporal Shrine shimmers with the energy of possibility — every "
        "change that was ever made hangs in the air like frozen lightning. "
        "The Time Keeper, an ancient figure who moves slightly out of phase with "
        "the present, greets you: 'All your actions are recorded. u undoes the "
        "last change — it steps backward through your edit history. Press it again "
        "and again to undo further. Ctrl-r redoes what you have undone — it steps "
        "forward again. And U — capital U — restores the entire current line to "
        "its state when you first moved to it, undoing all changes to that line at "
        "once. Fear not the mistake. In Vim, nothing is permanent until you choose "
        "it to be. Edit boldly — u is always there.'"
    ),
    "story_outro": (
        "The Time Keeper smiles — a rare expression on their timeless face. "
        "'You have learned that mistakes are not failures — they are steps in "
        "the editing process,' they say. 'u and Ctrl-r give you the courage to "
        "experiment. Now you approach the final chapters. Window Wizardry, "
        "Ex Commands, and then — the Final Dungeon. Lord MOUSER awaits. "
        "Prepare yourself with everything you have learned.'"
    ),
    "lesson_summary": (
        "u = undo the last change. Ctrl-r = redo (undo the undo). "
        "U = undo all changes to the current line (since you moved to it). "
        "Vim keeps full undo history — press u repeatedly to go back further."
    ),
    "boss_dialogue": (
        "Vimicus: 'u is the safety net that makes bold editing possible. "
        "Never fear making a change — u undoes it. Ctrl-r brings it back. "
        "And U is a nuclear option for a single line. Use them freely.'"
    ),
    "challenges": [
        {
            "id": "c17_01",
            "type": "EditChallenge",
            "story": (
                "You made a hasty deletion and removed the wrong word. "
                "The Time Keeper says calmly: 'Step back. Undo your last action.'"
            ),
            "instruction": "The word 'sacred' was just deleted. Use u to undo the deletion.",
            "initial_text": "The  text must be preserved",
            "initial_cursor": (0, 4),
            "target_cursor": None,
            "target_text": "The sacred text must be preserved",
            "required_motions": ["u"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "u undoes the most recent change.",
                "Press u once to restore the deleted word.",
                "Just press u — the deletion is reversed.",
            ],
        },
        {
            "id": "c17_02",
            "type": "EditChallenge",
            "story": (
                "You undid too much and now need to redo a change. "
                "The Time Keeper raises an eyebrow: 'You went too far back. Redo.'"
            ),
            "instruction": "The line 'return True' was undone. Use Ctrl-r to redo it.",
            "initial_text": (
                "def is_valid(self):\n"
                "    pass"
            ),
            "initial_cursor": (1, 4),
            "target_cursor": None,
            "target_text": (
                "def is_valid(self):\n"
                "    return True"
            ),
            "required_motions": ["Ctrl-r"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "Ctrl-r redoes the last undone change.",
                "Press Ctrl-r to restore what was undone.",
                "Hold Ctrl and press r to redo.",
            ],
        },
        {
            "id": "c17_03",
            "type": "EditChallenge",
            "story": (
                "An entire line was corrupted with multiple bad edits. "
                "The Time Keeper says: 'U restores the line to its original state "
                "since you arrived on it. One command, clean slate.'"
            ),
            "instruction": "Use U to restore the corrupted line to its original content.",
            "initial_text": "config: VALID_SETTING = true",
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": "config: VALID_SETTING = true",
            "required_motions": ["U"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "U undoes all changes made to the current line since you moved to it.",
                "If the line shows corruption, press U to restore its original state.",
                "Just press U — capital U undoes all changes to the whole line.",
            ],
        },
    ],
}
