# chapter_04.py
"""Chapter 4: The Finder's Path — find character motions."""

CHAPTER = {
    "number": 4,
    "title": "The Finder's Path",
    "location": "The Bug Jungle",
    "motions_taught": ["f{char}", "F{char}", "t{char}", "T{char}", ";", ","],
    "story_intro": (
        "The Bug Jungle is dense and treacherous — code crawls across every leaf "
        "and vine, tangled with symbols and strange identifiers. The Jungle Scout, "
        "a wiry tracker who speaks in terse commands, emerges from the undergrowth: "
        "'Out here, you can't afford to step character by character. You find what "
        "you're looking for and you GO there. f jumps forward to the next occurrence "
        "of any character on the line — f( finds the next open paren, fX finds the "
        "next X. F does the same, but backward. t and T work like f and F, but land "
        "one character BEFORE the target — useful when you want to stop just short. "
        "And when you need to repeat the find, ; continues in the same direction, "
        ", reverses it. These are the tracker's tools. Use them well.'"
    ),
    "story_outro": (
        "The Scout nods approvingly as you emerge from the jungle's depths. "
        "'You tracked through the code like a seasoned hunter,' it says. "
        "'f, t, ;, and , — these will save you countless keystrokes in real battles. "
        "But what happens when you must search across many lines, not just one? "
        "The Oracle's Pool awaits you. Its waters show patterns spanning the whole "
        "text. Move on, Seeker.'"
    ),
    "lesson_summary": (
        "f{c} finds next char c on line. F{c} finds backward. "
        "t{c} moves to just before char c. T{c} moves just after c going backward. "
        "; repeats the last f/F/t/T in same direction. , repeats in reverse."
    ),
    "boss_dialogue": (
        "Vimicus: 'f and t are precision tools. f( places you ON the paren — "
        "good for navigation. t( places you BEFORE it — good before operators. "
        "And ; lets you repeat without retyping. One motion, many uses.'"
    ),
    "challenges": [
        {
            "id": "c04_01",
            "type": "SpecificMotionChallenge",
            "story": (
                "A line of code hides a bug at the first open parenthesis. "
                "The Scout whispers, 'Find the paren — fast.'"
            ),
            "instruction": "Use f( to jump to the first open parenthesis.",
            "initial_text": "function cast_spell(mana, target) { return effect; }",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 19),
            "target_text": None,
            "required_motions": ["f"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "Press f followed by the character you want to find.",
                "Type f( to jump forward to the first ( on the line.",
                "f( in two keystrokes places you on the parenthesis.",
            ],
        },
        {
            "id": "c04_02",
            "type": "SpecificMotionChallenge",
            "story": (
                "The jungle log shows a line with multiple equals signs. "
                "'The third = holds the corrupted value,' the Scout says. "
                "'Reach it without counting characters.'"
            ),
            "instruction": "Use f= then ; to reach the third = on the line.",
            "initial_text": "config = {level=1, power=999, status=corrupted}",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 30),
            "target_text": None,
            "required_motions": ["f", ";"],
            "required_sequence": None,
            "par": 4,
            "hints": [
                "f= jumps to the first = on the line.",
                "Press ; to repeat the find and jump to the next =.",
                "f= then ; ; gets you to the third = in four keystrokes.",
            ],
        },
        {
            "id": "c04_03",
            "type": "SpecificMotionChallenge",
            "story": (
                "A corrupted jungle vine reads backward. The Scout shows you "
                "how to retreat: 'F finds the character behind you.'"
            ),
            "instruction": "Use F to find the @ symbol to the left of the cursor.",
            "initial_text": "root@jungle:/src/bug$ find . -name '*.py'",
            "initial_cursor": (0, 20),
            "target_cursor": (0, 4),
            "target_text": None,
            "required_motions": ["F"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "F searches backward (to the left) for a character.",
                "Type F@ to jump backward to the @ symbol.",
                "F@ lands you on the @ in 'root@jungle'.",
            ],
        },
        {
            "id": "c04_04",
            "type": "SpecificMotionChallenge",
            "story": (
                "The Scout points at a function call deep in the jungle code. "
                "'t is a precise tool — it stops just before the target. "
                "Use it to position before the closing paren to delete the argument.'"
            ),
            "instruction": "Use t) to position just before the closing parenthesis.",
            "initial_text": "delete_node(corrupted_data)",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 25),
            "target_text": None,
            "required_motions": ["t"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "t{char} moves to one character BEFORE the target.",
                "t) will position you on 'a' in 'data', just before the ).",
                "Type t) to land before the closing parenthesis.",
            ],
        },
        {
            "id": "c04_05",
            "type": "SpecificMotionChallenge",
            "story": (
                "The final jungle trial: a line full of traps. The Scout crosses "
                "their arms: 'Navigate using f, t, ;, and , — forward and back. "
                "Reach the marked X without using hjkl or word motions.'"
            ),
            "instruction": "Use f, t, ; and , to navigate to the X.",
            "initial_text": "trap[0]:skip, trap[1]:skip, trap[2]:X_found, trap[3]:skip",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 30),
            "target_text": None,
            "required_motions": ["f", "t", ";"],
            "required_sequence": None,
            "par": 4,
            "hints": [
                "Try fX to jump directly to X.",
                "fX lands you exactly on the X in two keystrokes.",
                "f then X — Vim jumps to the next X on the line.",
            ],
        },
    ],
}
