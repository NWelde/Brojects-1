# chapter_14.py
"""Chapter 14: Register Vaults — named registers."""

CHAPTER = {
    "number": 14,
    "title": "Register Vaults",
    "location": "The Storage Halls",
    "motions_taught": ['"[reg]y', '"[reg]p', '"_', "numbered registers"],
    "story_intro": (
        "The Storage Halls are a labyrinth of vaults, each labeled with a letter "
        "or number. The Vault Keeper, who jingles with keys, explains: 'When you "
        "yank or delete, where does the text go? Into registers — named storage "
        "locations. The unnamed register \" holds your last yank or delete. "
        "Numbered registers 1-9 hold your last 9 deletions in a history. "
        "But YOU can choose: \"ay yanks into register a. \"ap pastes from register a. "
        "This lets you hold multiple pieces of text at once — yank a function name "
        "into a, yank a file path into b, and paste either one anywhere. "
        "And \"_ is the black hole register — delete into it and the text is truly "
        "gone, not overwriting your unnamed register. Manage your vaults wisely.'"
    ),
    "story_outro": (
        "The Vault Keeper locks the final vault and nods. 'You understand storage "
        "now,' they say. 'Multiple yanks, named locations, the black hole. "
        "In real work, you will use registers constantly — collecting pieces of "
        "code from different places and assembling them elsewhere. "
        "The Recording Chamber lies ahead. There, you will learn macros — "
        "recording sequences of commands to replay at will.'"
    ),
    "lesson_summary": (
        '"[a]yy = yank line into register a. "[a]p = paste from register a. '
        '"_ = black hole register (text is discarded). '
        "Numbered registers 1-9 hold deletion history automatically. "
        ":reg shows all register contents."
    ),
    "boss_dialogue": (
        "Vimicus: 'Registers are the difference between juggling and organizing. "
        "\"ayiw to save a word, \"byy to save a line — now you have both ready. "
        "And \"_dd deletes a line without clobbering your yank buffer. Pure control.'"
    ),
    "challenges": [
        {
            "id": "c14_01",
            "type": "EditChallenge",
            "story": (
                "Two code fragments must be swapped. The Vault Keeper lays them "
                "out: 'Yank the first into register a, the second into register b, "
                "then paste them in the opposite positions.'"
            ),
            "instruction": "Use \"ayiw on 'alpha' and \"byiw on 'beta', then paste each in the other's place.",
            "initial_text": (
                "primary: alpha\n"
                "secondary: beta"
            ),
            "initial_cursor": (0, 9),
            "target_cursor": None,
            "target_text": (
                "primary: beta\n"
                "secondary: alpha"
            ),
            "required_motions": ['"a', '"b'],
            "required_sequence": None,
            "par": 18,
            "hints": [
                '"ayiw yanks the inner word into register a.',
                'Navigate to beta on line 2, then "byiw to yank into b.',
                'Then place cursor on beta position and "ap — then move to alpha position and "bp.',
            ],
        },
        {
            "id": "c14_02",
            "type": "EditChallenge",
            "story": (
                "A line of log noise must be removed WITHOUT losing the current "
                "yank buffer. The Vault Keeper warns: 'dd would overwrite your "
                "stored yank. Use the black hole instead.'"
            ),
            "instruction": "Use \"_dd to delete the noise line without affecting the unnamed register.",
            "initial_text": (
                "important: keep this text available for pasting\n"
                "NOISE: this line must die silently\n"
                "target: paste the important text here: "
            ),
            "initial_cursor": (1, 0),
            "target_cursor": None,
            "target_text": (
                "important: keep this text available for pasting\n"
                "target: paste the important text here: "
            ),
            "required_motions": ['"_'],
            "required_sequence": None,
            "par": 4,
            "hints": [
                '"_ is the black hole register — anything sent there is discarded.',
                '"_dd deletes the current line into the void, leaving your yank intact.',
                'Type " then _ then dd to delete into the black hole.',
            ],
        },
        {
            "id": "c14_03",
            "type": "EditChallenge",
            "story": (
                "A spell component appears at the top and must be reproduced at "
                "three specific locations below. The Keeper says: 'Yank it into "
                "a named register — then you can paste it repeatedly.'"
            ),
            "instruction": "Yank 'MANA_CRYSTAL' into register m with \"myiw, then paste it at each placeholder.",
            "initial_text": (
                "component: MANA_CRYSTAL\n"
                "slot_1: ___\n"
                "slot_2: ___\n"
                "slot_3: ___"
            ),
            "initial_cursor": (0, 11),
            "target_cursor": None,
            "target_text": (
                "component: MANA_CRYSTAL\n"
                "slot_1: MANA_CRYSTAL\n"
                "slot_2: MANA_CRYSTAL\n"
                "slot_3: MANA_CRYSTAL"
            ),
            "required_motions": ['"m', '"'],
            "required_sequence": None,
            "par": 20,
            "hints": [
                '"myiw yanks the word under cursor into register m.',
                'Navigate to each ___ placeholder. ciw then "mp to paste from register m.',
                'Or: position on ___ and use "_dp — "m then p pastes register m contents.',
            ],
        },
        {
            "id": "c14_04",
            "type": "EditChallenge",
            "story": (
                "The final vault challenge: a template that needs two different "
                "yanked values pasted in specific positions. Both values live "
                "in the same file — use two registers to hold them simultaneously."
            ),
            "instruction": "Yank 'HERO' into register h and 'DRAGON' into register d, then paste each at the blanks.",
            "initial_text": (
                "Character: HERO\n"
                "Enemy: DRAGON\n"
                "Story: ___ slays the ___"
            ),
            "initial_cursor": (0, 11),
            "target_cursor": None,
            "target_text": (
                "Character: HERO\n"
                "Enemy: DRAGON\n"
                "Story: HERO slays the DRAGON"
            ),
            "required_motions": ['"h', '"d'],
            "required_sequence": None,
            "par": 22,
            "hints": [
                '"hyiw on HERO, then "dyiw on DRAGON to store both.',
                'Navigate to "Story:" line. On first ___, use ciw then "hp.',
                'On second ___, use ciw then "dp to paste DRAGON.',
            ],
        },
    ],
}
