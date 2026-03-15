# chapter_02.py
"""Chapter 2: Words of Power — word motions."""

CHAPTER = {
    "number": 2,
    "title": "Words of Power",
    "location": "The Word Forest",
    "motions_taught": ["w", "b", "e", "W", "B", "E", "ge", "gE"],
    "story_intro": (
        "The Word Forest stretches before you, its canopy formed from interlocking "
        "sentences that twist through the sky like vines. Ancient word-spirits drift "
        "between the syllables, whispering secrets. The Forest Elder materializes from "
        "the mist: 'In the Forest of Words, every space is a boundary, every word a "
        "stepping stone. The crude pilgrim shuffles character by character — but you "
        "will learn to leap between words like a hawk between branches. "
        "w leaps forward to the start of the next word. b retreats to the start of the "
        "previous word. e lands on the end of the current word. W, B, and E do the same "
        "but treat punctuation as part of the word — they leap only on whitespace. "
        "Master these, and the forest will part before you.'"
    ),
    "story_outro": (
        "The Elder bows as you clear the final trial. 'You move through words like "
        "wind through leaves,' it says. 'The Word Forest acknowledges you as a true "
        "navigator of text. But words alone are not enough — a line has a beginning "
        "and an end, and mastery of those boundaries awaits you at the Line Bridge. "
        "Go now. The bridge keepers are expecting you.'"
    ),
    "lesson_summary": (
        "Word motions let you leap across text efficiently. "
        "w/b/e move by small words (stopping at punctuation). "
        "W/B/E move by WORDS (only whitespace counts as separator). "
        "ge/gE move backward to the end of the previous word."
    ),
    "boss_dialogue": (
        "Vimicus: 'Word motions are the difference between crawling and flying through "
        "text. A single w can replace a dozen l presses. Remember: w for next word start, "
        "e for word end, b for word back. Your journey through the forest has made you faster.'"
    ),
    "challenges": [
        {
            "id": "c02_01",
            "type": "MovementChallenge",
            "story": (
                "A glowing tome lies open before you. The Elder points to a rune deep "
                "within a sentence. 'Reach it word by word,' it instructs."
            ),
            "instruction": "Use w to jump word by word. Navigate to 'ancient' (the 5th word).",
            "initial_text": "The quick brown fox ancient secret lies here",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 20),
            "target_text": None,
            "required_motions": ["w"],
            "required_sequence": None,
            "par": 4,
            "hints": [
                "Press w to jump to the start of the next word.",
                "Each w press moves you one word forward.",
                "Press w four times to reach 'ancient' from 'The'.",
            ],
        },
        {
            "id": "c02_02",
            "type": "MovementChallenge",
            "story": (
                "A forest spirit has stolen words from a spell and scattered them backward. "
                "'Retrieve the first word by moving back,' the Elder urges."
            ),
            "instruction": "Use b to move backward. Navigate from 'end' to the word 'Retrieve'.",
            "initial_text": "Retrieve the stolen spell from the cursed end",
            "initial_cursor": (0, 40),
            "target_cursor": (0, 0),
            "target_text": None,
            "required_motions": ["b"],
            "required_sequence": None,
            "par": 7,
            "hints": [
                "Press b to jump backward to the start of the previous word.",
                "Keep pressing b until you reach the beginning.",
                "You need 7 b presses to go from 'end' back to 'Retrieve'.",
            ],
        },
        {
            "id": "c02_03",
            "type": "MovementChallenge",
            "story": (
                "The Elder shows you a code fragment from a corrupted forest scroll. "
                "'These are WORDS with punctuation woven in. Use W to leap over them all.'"
            ),
            "instruction": "Use W to jump to 'error_handler' — leap over punctuation-laden tokens.",
            "initial_text": "parse_tree->node.value = error_handler(code)",
            "initial_cursor": (0, 0),
            "target_cursor": (0, 23),
            "target_text": None,
            "required_motions": ["W"],
            "required_sequence": None,
            "par": 3,
            "hints": [
                "W jumps over WORDS separated only by whitespace (ignores punctuation).",
                "parse_tree->node.value is one WORD, = is one WORD, error_handler(code) is one WORD.",
                "Press W twice from the start to land on 'error_handler'.",
            ],
        },
        {
            "id": "c02_04",
            "type": "MovementChallenge",
            "story": (
                "The Elder weaves three lines of magical text together. "
                "'Navigate this incantation using e — land on word endings, not beginnings.'"
            ),
            "instruction": "Use e to land on the end of 'forest' on line 2.",
            "initial_text": (
                "Through the ancient word forest\n"
                "the spirits of the forest sing\n"
                "their song echoes endlessly"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (1, 19),
            "target_text": None,
            "required_motions": ["e"],
            "required_sequence": None,
            "par": 8,
            "hints": [
                "e moves to the last character of the current or next word.",
                "You can also use j to move to the next line, then e.",
                "Try: e e e e (end of 'Through','the','ancient','word') then j then e e e e.",
            ],
        },
        {
            "id": "c02_05",
            "type": "SpecificMotionChallenge",
            "story": (
                "The Elder presents the final challenge: a multi-line forest map. "
                "'Use a combination of word motions to reach the hidden glyph,' it says. "
                "'Show me you can move forward AND backward with ease.'"
            ),
            "instruction": "Navigate to the word 'GLYPH' using only word motions (w, b, e, W, B, E).",
            "initial_text": (
                "forest.path -> deeper.into -> the\n"
                "heart.of -> the.word -> GLYPH\n"
                "realm.below -> the.canopy"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (1, 23),
            "target_text": None,
            "required_motions": ["w", "W", "e", "E", "b", "B"],
            "required_sequence": None,
            "par": 6,
            "hints": [
                "Use W (capital) to skip over punctuation-heavy tokens quickly.",
                "W W W W W from the start will land you on 'GLYPH'.",
                "Try: W W W W W — each W leaps a full whitespace-separated token.",
            ],
        },
    ],
}
