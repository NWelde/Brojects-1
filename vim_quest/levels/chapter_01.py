# chapter_01.py
"""Chapter 1: The Awakening — hjkl movement."""

CHAPTER = {
    "number": 1,
    "title": "The Awakening",
    "location": "The Vim Sanctuary",
    "motions_taught": ["h", "j", "k", "l"],
    "story_intro": (
        "You open your eyes in a dimly lit chamber. Ancient runes glow on the walls, "
        "and a spectral voice fills the air: 'Welcome, Initiate. You have been chosen "
        "to learn the Way of Vim — the sacred art of editing text with pure intention.' "
        "Before you stands the Guardian of the Sanctuary, a towering figure made of "
        "shimmering keystrokes. 'First,' it says, 'you must master the Sacred Four "
        "Directions: h, j, k, and l. These are your compass in the world of Vim. "
        "Arrow keys are for the uninitiated. Here, you move with purpose.'"
    ),
    "story_outro": (
        "The Guardian nods slowly as you complete the final trial. 'You have proven "
        "yourself worthy of the Sacred Four Directions,' it intones. 'The hjkl keys "
        "will carry you through many battles to come. But the Vim Sanctuary holds "
        "deeper secrets — words, lines, and patterns await your mastery. The Word "
        "Forest lies ahead. Steel your fingers, Initiate.' A door of light opens "
        "before you."
    ),
    "lesson_summary": (
        "You have mastered h, j, k, l — the Sacred Four Directions. "
        "h moves left, l moves right, j moves down, k moves up. "
        "Never reach for the arrow keys again."
    ),
    "boss_dialogue": (
        "Vimicus: 'The Sacred Four are now yours. But do not grow complacent — "
        "in Vim, every keystroke is precious. You have taken your first steps "
        "on a long road. The Word Forest will test you further.'"
    ),
    "challenges": [
        {
            "id": "c01_01",
            "type": "MovementChallenge",
            "story": (
                "A sacred inscription glows on the sanctuary wall. The Guardian points "
                "to a glowing rune at the far end of the first line. 'Reach it,' it commands."
            ),
            "instruction": "Move the cursor right to reach the glowing rune marked by X.",
            "initial_text": "sanctuary....X",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 13),
            "target_text": None,
            "required_motions": None,
            "required_sequence": None,
            "par": 5,
            "hints": [
                "Press l to move right one character at a time.",
                "Keep pressing l until you reach the X.",
                "l l l l l l l l l l l l l — or use a count like 13l.",
            ],
        },
        {
            "id": "c01_02",
            "type": "MovementChallenge",
            "story": (
                "The Guardian gestures to a glowing crystal on the floor below. "
                "'Descend,' it says. 'Learn that j carries you downward through the text.'"
            ),
            "instruction": "Move the cursor down to the crystal marked by * on the last line.",
            "initial_text": "~~ Vim Sanctuary ~~\n  pillar  pillar  \n  pillar  pillar  \n      [*crystal*]  ",
            "initial_cursor": (0, 0),
            "target_cursor": (3, 6),
            "target_text": None,
            "required_motions": None,
            "required_sequence": None,
            "par": 6,
            "hints": [
                "Press j to move down one line at a time.",
                "After moving down with j, use l to move right.",
                "Try: j j j then l l l l l l to reach the crystal.",
            ],
        },
        {
            "id": "c01_03",
            "type": "MovementChallenge",
            "story": (
                "A floating scroll drifts upward. The Guardian says, "
                "'k carries you upward — back toward the heavens. Reach the ancient seal.'"
            ),
            "instruction": "Navigate to the ancient seal marked [SEAL] — it is above and to the right.",
            "initial_text": "====[SEAL]====\npillar     pillar\npillar     pillar\n   you start here",
            "initial_cursor": (3, 3),
            "target_cursor": (0, 4),
            "target_text": None,
            "required_motions": None,
            "required_sequence": None,
            "par": 5,
            "hints": [
                "Press k to move up one line.",
                "You need to go up (k) and then adjust horizontally (h or l).",
                "Try: k k k then l to land on the S in SEAL.",
            ],
        },
        {
            "id": "c01_04",
            "type": "MovementChallenge",
            "story": (
                "The Guardian draws a final map in the air — a maze of the sanctuary's "
                "inner chambers. 'Navigate to the altar,' it says. "
                "'Use all four directions. This is your first true test.'"
            ),
            "instruction": "Navigate the sanctuary maze to reach the altar marked @.",
            "initial_text": (
                "################################\n"
                "#  start>                      #\n"
                "#         ########             #\n"
                "#                #             #\n"
                "#  ######        #   @altar     #\n"
                "#                              #\n"
                "################################"
            ),
            "initial_cursor": (1, 9),
            "target_cursor": (4, 21),
            "target_text": None,
            "required_motions": None,
            "required_sequence": None,
            "par": 14,
            "hints": [
                "Use h, j, k, l to navigate. h=left, l=right, j=down, k=up.",
                "Move right with l, then down with j, to find the altar.",
                "From start: l l l l l l l l l l l l j j j — then find the @.",
            ],
        },
    ],
}
