# chapter_05.py
"""Chapter 5: Search & Destroy — search motions."""

CHAPTER = {
    "number": 5,
    "title": "Search & Destroy",
    "location": "The Oracle's Pool",
    "motions_taught": ["/", "?", "n", "N", "*", "#"],
    "story_intro": (
        "The Oracle's Pool is a vast mirror of still water that reflects not "
        "the sky above, but the text within. Images of words ripple across its "
        "surface. The Oracle itself — an ageless entity of shimmering patterns — "
        "speaks in echoes: 'f and t are tools of the line. But I see across all "
        "lines, through the entire text. / searches forward for any pattern you "
        "name. ? searches backward. n repeats your search in the same direction, "
        "N reverses it. And * — ah, *. Stand on any word and press * to instantly "
        "search for every occurrence of that exact word in the buffer. # does the "
        "same in reverse. With these arts, no piece of text can hide from you.'"
    ),
    "story_outro": (
        "The Oracle's reflection fades as you complete the final challenge. "
        "'You have learned to see across the text,' it says. 'But seeing is not "
        "enough — you must also change what you find. The Mage Academy will teach "
        "you insertion, the art of adding to the text what is not yet there. "
        "The Mages await your arrival.'"
    ),
    "lesson_summary": (
        "/ searches forward for a pattern. ? searches backward. "
        "n repeats the search in the same direction. N repeats in reverse. "
        "* searches for the word under the cursor (forward). # searches backward. "
        "Press Enter after typing your search pattern."
    ),
    "boss_dialogue": (
        "Vimicus: 'Search is the Oracle's gift. / and ? let you name any pattern "
        "and leap to it across the entire buffer. With n and N you can chase every "
        "occurrence. And * is pure speed — one key to find the current word everywhere.'"
    ),
    "challenges": [
        {
            "id": "c05_01",
            "type": "SpecificMotionChallenge",
            "story": (
                "The Oracle's Pool shows a scroll of ancient spells. "
                "One spell contains a dangerous keyword. "
                "'Find it,' the Oracle commands. 'Search forward.'"
            ),
            "instruction": "Use / to search for 'forbidden' and press Enter to jump there.",
            "initial_text": (
                "Spell of light: illuminate\n"
                "Spell of wind: gust\n"
                "Spell of forbidden darkness: corrupt\n"
                "Spell of water: cleanse\n"
                "Spell of earth: fortify"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (2, 9),
            "target_text": None,
            "required_motions": ["/"],
            "required_sequence": None,
            "par": 10,
            "hints": [
                "Press / to open the search prompt, type your query, then Enter.",
                "Type /forbidden then press Enter to jump to that word.",
                "/forbidden<Enter> — the cursor lands on the 'f' in 'forbidden'.",
            ],
        },
        {
            "id": "c05_02",
            "type": "SpecificMotionChallenge",
            "story": (
                "The Pool reveals a debug log with repeated error codes. "
                "'Find them all,' the Oracle says. 'Use n to repeat your search "
                "and count the occurrences.'"
            ),
            "instruction": "Search for 'ERROR' with /, then use n to jump to the third occurrence.",
            "initial_text": (
                "INFO: system boot complete\n"
                "ERROR: mana overflow detected\n"
                "INFO: attempting recovery\n"
                "ERROR: recovery failed\n"
                "INFO: secondary system engaged\n"
                "ERROR: secondary failure -- CRITICAL"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (5, 0),
            "target_text": None,
            "required_motions": ["/", "n"],
            "required_sequence": None,
            "par": 9,
            "hints": [
                "First search: /ERROR<Enter> takes you to the first ERROR.",
                "Then press n to jump to the next occurrence.",
                "/ERROR<Enter> then n n takes you to the third ERROR.",
            ],
        },
        {
            "id": "c05_03",
            "type": "SpecificMotionChallenge",
            "story": (
                "The Oracle shows a code file where the same variable name appears "
                "many times. 'Stand on the word. Press *. Let the pattern do the work.'"
            ),
            "instruction": "Place cursor on 'mana', then use * to find the next occurrence.",
            "initial_text": (
                "def cast(mana, target):\n"
                "    if mana < 10:\n"
                "        raise InsufficientMana\n"
                "    target.hp -= mana * 2\n"
                "    return mana"
            ),
            "initial_cursor": (0, 8),
            "target_cursor": (1, 7),
            "target_text": None,
            "required_motions": ["*"],
            "required_sequence": None,
            "par": 1,
            "hints": [
                "With your cursor on a word, * searches for the next occurrence of that whole word.",
                "Press * once from 'mana' on line 1 to jump to 'mana' on line 2.",
                "Just press * — it searches forward for the exact word under the cursor.",
            ],
        },
        {
            "id": "c05_04",
            "type": "SpecificMotionChallenge",
            "story": (
                "The Oracle's final test: a corrupted grimoire where a secret phrase "
                "is hidden far from the end. 'Search backward,' it intones. "
                "'? looks behind you in the text.'"
            ),
            "instruction": "Use ? to search backward for 'GRIMOIRE_KEY' from the bottom of the file.",
            "initial_text": (
                "page 1: ordinary spells\n"
                "GRIMOIRE_KEY: xk9-vim-42\n"
                "page 2: intermediate spells\n"
                "page 3: advanced spells\n"
                "page 4: forbidden spells\n"
                "page 5: [CLASSIFIED]"
            ),
            "initial_cursor": (5, 0),
            "target_cursor": (1, 0),
            "target_text": None,
            "required_motions": ["?"],
            "required_sequence": None,
            "par": 14,
            "hints": [
                "Press ? to search backward (upward in the file).",
                "Type ?GRIMOIRE_KEY then press Enter.",
                "?GRIMOIRE_KEY<Enter> jumps backward to the key on line 2.",
            ],
        },
    ],
}
