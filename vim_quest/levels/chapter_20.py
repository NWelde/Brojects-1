# chapter_20.py
"""Chapter 20: The Final Dungeon — Lord MOUSER's Fortress."""

CHAPTER = {
    "number": 20,
    "title": "The Final Dungeon",
    "location": "Lord MOUSER's Fortress",
    "motions_taught": [],  # All previously learned skills
    "story_intro": (
        "You stand before the gates of Lord MOUSER's Fortress — a dark citadel "
        "built from corrupted text, broken indentation, and malformed code. "
        "Lord MOUSER, the Mouse-Dependent Overlord, has enslaved countless editors "
        "who were too weak to use Vim properly. His fortress is maintained by "
        "terrible editing habits: clicking, arrow keys, and worst of all, "
        "SELECTING TEXT WITH A MOUSE. "
        "Vimicus appears beside you one final time: 'Every skill you have learned "
        "will be tested here. The five stages of the fortress demand navigation, "
        "search, editing, macro mastery, and finally — the great ex-command purge. "
        "Lord MOUSER's power weakens with each stage you complete. Go now. "
        "Show him what a true Vim wielder can do.'"
    ),
    "story_outro": (
        "As the final ex command executes, the fortress shatters. Lord MOUSER "
        "dissolves into a cascade of mouse-click sound effects, screaming: "
        "'IMPOSSIBLE! How can you edit without a mouse?! HOW?!' "
        "The corrupted text reforms into clean, beautiful, properly-structured code. "
        "Vimicus bows deeply. 'You have done it,' they say. 'You have mastered "
        "the Way of Vim. From this day forward, you will never reach for the mouse "
        "when text calls. You will never fumble with arrow keys when hjkl suffice. "
        "You are a Vim wielder. Go forth, and edit the world.'"
    ),
    "lesson_summary": (
        "The final dungeon tested all 20 chapters of Vim mastery: "
        "Navigation (hjkl, words, lines, find, search), "
        "Editing (insert, delete, change, yank/paste, replace), "
        "Power features (counts, visual, text objects, marks, registers, macros), "
        "and Ex commands (:s, :g, :norm). "
        "You are now a Vim master. The journey continues in your editor."
    ),
    "boss_dialogue": (
        "Vimicus: 'Lord MOUSER is defeated. But the true enemy is habit — "
        "the habit of reaching for the mouse, of pressing arrow keys, of clicking "
        "to position the cursor. Fight that enemy every day. Use what you have "
        "learned. And remember: the best Vim users are always still learning.'"
    ),
    "challenges": [
        {
            "id": "c20_01",
            "type": "MovementChallenge",
            "story": (
                "Stage 1 — The Gatehouse: Lord MOUSER's fortress entrance is a "
                "labyrinth of text. Navigate to the gate control panel using "
                "all your movement arts — hjkl, word motions, line jumps, and find."
            ),
            "instruction": "Navigate from START to the GATE_CONTROL panel using efficient motions.",
            "initial_text": (
                "################################\n"
                "# FORTRESS ENTRANCE            #\n"
                "#   [START]          .         #\n"
                "#           . . . . .          #\n"
                "#                    .         #\n"
                "# . . . . . . . . . .          #\n"
                "#                              #\n"
                "# [GATE_CONTROL]               #\n"
                "################################"
            ),
            "initial_cursor": (2, 5),
            "target_cursor": (7, 3),
            "target_text": None,
            "required_motions": None,
            "required_sequence": None,
            "par": 10,
            "hints": [
                "Use j to move down and h/l to move horizontally.",
                "5j from line 3 puts you on line 8. Then use ^ or 0 to reach line start.",
                "5j then ^ to jump to the first non-blank character of GATE_CONTROL.",
            ],
        },
        {
            "id": "c20_02",
            "type": "SpecificMotionChallenge",
            "story": (
                "Stage 2 — The Search Chamber: Lord MOUSER has hidden the fortress "
                "password among thousands of decoy lines. "
                "Find it with search — then verify its location with a mark."
            ),
            "instruction": "Use / to find 'FORTRESS_PASSWORD' and set mark 'p' on that line.",
            "initial_text": (
                "decoy_data: xxxxxxxxxxx\n"
                "decoy_data: xxxxxxxxxxx\n"
                "decoy_data: xxxxxxxxxxx\n"
                "FORTRESS_PASSWORD: vim_conquers_all_9000\n"
                "decoy_data: xxxxxxxxxxx\n"
                "decoy_data: xxxxxxxxxxx\n"
                "decoy_data: xxxxxxxxxxx"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": (3, 0),
            "target_text": None,
            "required_motions": ["/", "m"],
            "required_sequence": None,
            "par": 20,
            "hints": [
                "Use /FORTRESS_PASSWORD<Enter> to find the password line.",
                "After jumping to it, type mp to set mark 'p' for future reference.",
                "/FORTRESS_PASSWORD<Enter> then mp.",
            ],
        },
        {
            "id": "c20_03",
            "type": "EditChallenge",
            "story": (
                "Stage 3 — The Edit Chambers: The fortress source code is corrupted "
                "with MOUSER's tampering. Fix the three corrupted function stubs "
                "using change operations and text objects."
            ),
            "instruction": "Fix all three function bodies: replace 'CORRUPTED' content with the correct implementations.",
            "initial_text": (
                "def get_mana(self):\n"
                "    return CORRUPTED\n"
                "\n"
                "def set_mana(self, value):\n"
                "    self.mana = CORRUPTED\n"
                "\n"
                "def has_mana(self, cost):\n"
                "    return CORRUPTED"
            ),
            "initial_cursor": (1, 11),
            "target_cursor": None,
            "target_text": (
                "def get_mana(self):\n"
                "    return self.mana\n"
                "\n"
                "def set_mana(self, value):\n"
                "    self.mana = value\n"
                "\n"
                "def has_mana(self, cost):\n"
                "    return self.mana >= cost"
            ),
            "required_motions": ["ciw", "cw", "c"],
            "required_sequence": None,
            "par": 30,
            "hints": [
                "On line 2: ciw on 'CORRUPTED' to change it to 'self.mana'.",
                "On line 5: ciw on 'CORRUPTED' to change it to 'value'.",
                "On line 8: ciw on 'CORRUPTED' to change it to 'self.mana >= cost'.",
            ],
        },
        {
            "id": "c20_04",
            "type": "EditChallenge",
            "story": (
                "Stage 4 — The Macro Hall: MOUSER's trap has inserted repeated "
                "corruption tags into every function call. "
                "One macro can fix them all — record it once, replay it."
            ),
            "instruction": "Record a macro to remove '_CORRUPTED' suffix from each function call, then replay it.",
            "initial_text": (
                "cast_CORRUPTED(target)\n"
                "heal_CORRUPTED(player)\n"
                "dodge_CORRUPTED(attacker)\n"
                "strike_CORRUPTED(enemy)\n"
                "defend_CORRUPTED(self)"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "cast(target)\n"
                "heal(player)\n"
                "dodge(attacker)\n"
                "strike(enemy)\n"
                "defend(self)"
            ),
            "required_motions": ["q", "@", "f", "d", "t"],
            "required_sequence": None,
            "par": 18,
            "hints": [
                "Record: qa f_ dt( j q — find _, delete till (, move down, stop.",
                "f_ puts cursor on _. dt( deletes from _ up to (not including) (.",
                "Then @a @a @a @a to fix the remaining 4 lines.",
            ],
        },
        {
            "id": "c20_05",
            "type": "EditChallenge",
            "story": (
                "Stage 5 — The Final Purge: Lord MOUSER's last defense is a "
                "field of MOUSE_CLICK comments polluting the entire codebase. "
                "The great ex-command purge will end this. "
                "Vimicus shouts: 'Use :g to eliminate every trace of MOUSER!'"
            ),
            "instruction": "Use :%s/MOUSER/VIM/g to reclaim the code, then :g/^# MOUSE_CLICK/d to delete noise lines.",
            "initial_text": (
                "# MOUSE_CLICK was here\n"
                "class MOUSERController:\n"
                "# MOUSE_CLICK was here\n"
                "    def MOUSER_init(self):\n"
                "# MOUSE_CLICK was here\n"
                "        self.power = 'MOUSER_POWER'\n"
                "# MOUSE_CLICK was here\n"
                "    def MOUSER_attack(self):\n"
                "        return 'MOUSER strikes!'"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "class VIMController:\n"
                "    def VIM_init(self):\n"
                "        self.power = 'VIM_POWER'\n"
                "    def VIM_attack(self):\n"
                "        return 'VIM strikes!'"
            ),
            "required_motions": [":%s", ":g"],
            "required_sequence": None,
            "par": 35,
            "hints": [
                "First: :%s/MOUSER/VIM/g replaces all MOUSER references with VIM.",
                "Then: :g/^# MOUSE_CLICK/d deletes all lines starting with '# MOUSE_CLICK'.",
                "Two ex commands defeat Lord MOUSER: :%s then :g — the final purge.",
            ],
        },
    ],
}
