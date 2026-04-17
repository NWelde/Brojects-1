# chapter_03.py
"""Chapter 3: Line Mastery — line navigation."""

CHAPTER = {
    "number": 3,
    "title": "Line Mastery",
    "location": "The Line Bridge",
    "motions_taught": ["0", "^", "$", "gg", "G", "[n]G"],
    "story_intro": (
        "You arrive at the Line Bridge — an ancient stone span stretching across "
        "a chasm of infinite lines of text. The Bridge Keeper, a stern figure carved "
        "from granite, addresses you: 'Word motions carried you through the forest, "
        "but here you must master the line itself. Every line has a beginning and an "
        "end, a first non-blank character and a last. 0 takes you to the absolute "
        "start of a line. ^ takes you to the first non-blank character. $ takes you "
        "to the line end. And when you must cross the entire chasm — gg leaps to the "
        "very first line, G to the very last, and nG to any line you name. "
        "These are the pillars upon which the bridge stands.'"
    ),
    "story_outro": (
        "The Bridge Keeper steps aside as you complete the final crossing. "
        "'You have learned to command the line — to stand at its start, walk to "
        "its end, and leap between the first and last in a single bound,' it says. "
        "'The Bug Jungle lies beyond. There, you will learn to find specific "
        "characters within lines — a more precise art still. Cross now.'"
    ),
    "lesson_summary": (
        "Line navigation commands let you jump to key positions instantly. "
        "0 = absolute line start. ^ = first non-blank character. $ = line end. "
        "gg = first line of file. G = last line. nG = go to line n."
    ),
    "boss_dialogue": (
        "Vimicus: 'A true Vim wielder never drags the cursor to the line end "
        "with l. $ takes you there in one stroke. And gg/G traverse the entire "
        "file instantly. Time saved is power gained.'"
    ),
    "challenges": [
        {
            "id": "c03_01",
            "type": "MovementChallenge",
            "story": (
                "An ancient inscription is encoded at the very end of the first "
                "line of the bridge stone. The Keeper says, 'Reach the end of the line.'"
            ),
            "instruction": "Move to the end of the line using $.",
            "initial_text": "    The secret rune is hidden at the end of this line: [RUNE]",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 61),
            "target_text": None,
            "required_motions": ["$"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "Press $ to jump instantly to the end of the current line.",
                "$ works from any position on the line.",
                "Just press $ — one keystroke takes you to [RUNE].",
            ],
        },
        {
            "id": "c03_02",
            "type": "MovementChallenge",
            "story": (
                "The bridge scroll is indented with ritual spaces. "
                "'The first real word is your destination,' says the Keeper. "
                "'Use ^ to skip the leading spaces.'"
            ),
            "instruction": "Move to the first non-blank character using ^.",
            "initial_text": "        treasure_marker = 'FOUND'",
            "initial_cursor": (0, 25),
            "target_cursor": (0, 8),
            "target_text": None,
            "required_motions": ["^"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "^ moves to the first non-whitespace character on the line.",
                "Unlike 0, ^ skips leading spaces and tabs.",
                "Press ^ once to jump to 'treasure_marker'.",
            ],
        },
        {
            "id": "c03_03",
            "type": "MovementChallenge",
            "story": (
                "The Keeper unrolls a long scroll of bridge records. "
                "'The final entry holds the passage key. Leap to the last line,' it commands."
            ),
            "instruction": "Use G to jump to the last line of the scroll.",
            "initial_text": (
                "Bridge Log Entry 001: All clear\n"
                "Bridge Log Entry 002: Tremor detected\n"
                "Bridge Log Entry 003: Repairs made\n"
                "Bridge Log Entry 004: Traveler passed\n"
                "Bridge Log Entry 005: PASSAGE_KEY=vim_master"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (4, 0),
            "target_text": None,
            "required_motions": ["G"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "G jumps to the last line of the file/buffer.",
                "From any position, G takes you to the bottom.",
                "Press G once to reach the final log entry.",
            ],
        },
        {
            "id": "c03_04",
            "type": "MovementChallenge",
            "story": (
                "The Keeper reveals a tome with a hundred entries. "
                "'The seventh seal is on the third line. Go there directly,' "
                "it says. 'Do not crawl — leap.'"
            ),
            "instruction": "Use 3G to jump directly to line 3.",
            "initial_text": (
                "Seal 1: broken\n"
                "Seal 2: broken\n"
                "Seal 3: INTACT -- examine this\n"
                "Seal 4: broken\n"
                "Seal 5: broken"
            ),
            "initial_cursor": (4, 0),
            "target_cursor": (2, 0),
            "target_text": None,
            "required_motions": ["G"],
            "required_sequence": None,
            "par": 2,
            "hints": [
                "Type a number before G to jump to that line number.",
                "3G means 'go to line 3'. Lines are 1-indexed in Vim.",
                "Press 3 then G to jump to 'Seal 3'.",
            ],
        },
    ],
}
