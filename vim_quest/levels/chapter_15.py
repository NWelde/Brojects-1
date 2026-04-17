# chapter_15.py
"""Chapter 15: Macro Citadel — recording and replaying macros."""

CHAPTER = {
    "number": 15,
    "title": "Macro Citadel",
    "location": "The Recording Chamber",
    "motions_taught": ["q{a}", "q (stop)", "@{a}", "@@"],
    "story_intro": (
        "The Recording Chamber is filled with crystalline recording orbs, each "
        "capable of storing a sequence of commands. The Chronicler, an archivist "
        "of actions rather than words, speaks with precision: 'There is a higher "
        "art than knowing individual commands: recording sequences of them. "
        "q followed by a letter begins recording into that letter's macro register. "
        "You perform your commands normally — every keystroke is captured. "
        "Then q again stops the recording. Now, @ followed by that letter replays "
        "the entire recorded sequence instantly. @@ replays the last macro. "
        "A macro is just a recorded sequence — and it can be repeated with counts: "
        "100@a replays your macro 100 times. This is the power of automation: "
        "do something once perfectly, then replicate it endlessly.'"
    ),
    "story_outro": (
        "The Chronicler seals the final recording orb. 'You have discovered that "
        "repetition need not be tedious,' they say. 'A macro transforms twenty "
        "identical edits into one recording and one command. From here, you enter "
        "the Replace Realm — smaller in scope but precise in purpose. "
        "r and R await. Proceed.'"
    ),
    "lesson_summary": (
        "q{a} = start recording macro into register 'a'. "
        "q = stop recording. @{a} = replay macro 'a'. @@ = replay last macro. "
        "Macros capture all keystrokes including mode changes. "
        "Use counts: 5@a replays 5 times. Macros work best on repeated patterns."
    ),
    "boss_dialogue": (
        "Vimicus: 'The macro is the apex of Normal mode. Record once, replay "
        "anywhere, any number of times. qa to start, q to stop, @a to run, "
        "@@ to run again. Learn to think in macros — they compress time itself.'"
    ),
    "challenges": [
        {
            "id": "c15_01",
            "type": "EditChallenge",
            "story": (
                "The Chronicle shows a list where each item needs 'DONE: ' prepended. "
                "The Chronicler says: 'Record the transformation for one line, "
                "then replay it for the rest.'"
            ),
            "instruction": "Record a macro to add 'DONE: ' to the start of line 1, then replay it on lines 2-3.",
            "initial_text": (
                "learn hjkl\n"
                "learn word motions\n"
                "learn line navigation"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "DONE: learn hjkl\n"
                "DONE: learn word motions\n"
                "DONE: learn line navigation"
            ),
            "required_motions": ["q", "@"],
            "required_sequence": None,
            "par": 15,
            "hints": [
                "qa starts recording into register 'a'. Type I DONE: <Esc>j to prepend and move to next line.",
                "Then q stops recording. Now @a replays the macro on the next line.",
                "qa I DONE: <Esc> j q — then @a @a to apply to lines 2 and 3.",
            ],
        },
        {
            "id": "c15_02",
            "type": "EditChallenge",
            "story": (
                "A series of variable assignments all need their values updated. "
                "The pattern is consistent — perfect for a macro."
            ),
            "instruction": "Record a macro to change each '= 0' to '= 1' and replay it across all lines.",
            "initial_text": (
                "health = 0\n"
                "mana = 0\n"
                "stamina = 0\n"
                "focus = 0"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "health = 1\n"
                "mana = 1\n"
                "stamina = 1\n"
                "focus = 1"
            ),
            "required_motions": ["q", "@"],
            "required_sequence": None,
            "par": 14,
            "hints": [
                "Record: qa f0 r1 j q — find '0', replace with '1', move down, stop recording.",
                "Then @a three times (or 3@a) to fix the remaining lines.",
                "qa then f0 r1 j then q — @a @a @a for the rest.",
            ],
        },
        {
            "id": "c15_03",
            "type": "EditChallenge",
            "story": (
                "The final recording challenge: a set of function stubs all need "
                "a return statement added. Each function follows the same pattern."
            ),
            "instruction": "Record a macro to add 'return None' inside each empty function and replay it.",
            "initial_text": (
                "def init():\n"
                "    pass\n"
                "def reset():\n"
                "    pass\n"
                "def cleanup():\n"
                "    pass"
            ),
            "initial_cursor": (1, 4),
            "target_cursor": None,
            "target_text": (
                "def init():\n"
                "    return None\n"
                "def reset():\n"
                "    return None\n"
                "def cleanup():\n"
                "    return None"
            ),
            "required_motions": ["q", "@"],
            "required_sequence": None,
            "par": 20,
            "hints": [
                "Start on the 'pass' of the first function. Record: qa cc return None<Esc> 2j q",
                "cc changes the line, type 'return None', Escape, then 2j jumps to the next pass.",
                "Then @a @a to fix the remaining two functions.",
            ],
        },
    ],
}
