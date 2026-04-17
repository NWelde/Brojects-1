# chapter_19.py
"""Chapter 19: Ex Command Tower — ex command line."""

CHAPTER = {
    "number": 19,
    "title": "Ex Command Tower",
    "location": "The Command Spire",
    "motions_taught": [":s/pattern/replace/", ":%s", ":g/pattern/d", ":[n]", ":norm"],
    "story_intro": (
        "The Command Spire rises above all other structures — a great tower where "
        "the most powerful commands are spoken. The Spire Sage, who communicates "
        "in terse command-line syntax, addresses you: 'The : key opens the Ex "
        "command line — a direct line to the editor's engine. :s/old/new/ "
        "substitutes the first occurrence of old with new on the current line. "
        ":s/old/new/g substitutes all occurrences on the line. :%s/old/new/g "
        "substitutes across the ENTIRE file. The g flag means global; the i flag "
        "means case-insensitive. :g/pattern/d finds every line matching a pattern "
        "and deletes it. :[n] jumps to line n — faster than nG sometimes. "
        ":norm {commands} runs Normal mode commands on each line in a range. "
        "These are the spire's most powerful spells — use them with precision.'"
    ),
    "story_outro": (
        "The Sage bows low. 'You have climbed the Command Spire,' they say. "
        "':%s alone can refactor an entire file in one stroke. :g can purge every "
        "trace of corruption. These are the weapons of a senior Vim wielder. "
        "But the greatest test still awaits. Lord MOUSER's Fortress lies beyond "
        "the spire — a dungeon that will demand everything you have learned. "
        "All twenty skills. One final battle. Go now, and conquer.'"
    ),
    "lesson_summary": (
        ":s/pat/rep/ = substitute first match on current line. "
        ":s/pat/rep/g = substitute all on line. :%s/pat/rep/g = substitute in whole file. "
        ":g/pat/d = delete all lines matching pat. :[n] = go to line n. "
        ":norm {cmd} = run normal commands on a range of lines."
    ),
    "boss_dialogue": (
        "Vimicus: ':%s is the great equalizer. In one command you can rename a "
        "variable across a thousand-line file. :g/TODO/d clears all TODO comments. "
        "These ex commands are the reason Vim remains powerful even against "
        "modern editors with search-and-replace GUIs.'"
    ),
    "challenges": [
        {
            "id": "c19_01",
            "type": "EditChallenge",
            "story": (
                "The grimoire has a typo repeated throughout. The Sage points to "
                "the command line: 'One substitution command. Every occurrence. Done.'"
            ),
            "instruction": "Use :%s/speel/spell/g to fix all occurrences of the typo across the file.",
            "initial_text": (
                "Spire Record: Speel Corrections\n"
                "speel_one: fireball\n"
                "speel_two: icebolt\n"
                "speel_three: lightning\n"
                "all speels active"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "Spire Record: Speel Corrections\n"
                "spell_one: fireball\n"
                "spell_two: icebolt\n"
                "spell_three: lightning\n"
                "all spells active"
            ),
            "required_motions": [":%s"],
            "required_sequence": None,
            "par": 18,
            "hints": [
                ":%s/old/new/g substitutes 'old' with 'new' on every line in the file.",
                "Type :%s/speel/spell/g then press Enter.",
                "Note: line 1 contains 'Speel' with capital S — case matters unless you add /gi.",
            ],
        },
        {
            "id": "c19_02",
            "type": "EditChallenge",
            "story": (
                "The spire log is cluttered with debug lines that all start with DEBUG:. "
                "The Sage says: ':g finds and operates on matching lines.'"
            ),
            "instruction": "Use :g/^DEBUG/d to delete all lines starting with DEBUG.",
            "initial_text": (
                "INFO: system started\n"
                "DEBUG: init called\n"
                "INFO: loading config\n"
                "DEBUG: config path = /etc/vim\n"
                "DEBUG: parsing done\n"
                "INFO: ready"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "INFO: system started\n"
                "INFO: loading config\n"
                "INFO: ready"
            ),
            "required_motions": [":g"],
            "required_sequence": None,
            "par": 14,
            "hints": [
                ":g/pattern/d deletes every line that matches the pattern.",
                "^DEBUG matches lines that START with DEBUG.",
                "Type :g/^DEBUG/d then Enter to delete all DEBUG lines.",
            ],
        },
        {
            "id": "c19_03",
            "type": "EditChallenge",
            "story": (
                "A variable was renamed. Every occurrence of the old name must "
                "become the new name, but only within the function body (lines 2-5). "
                "The Sage says: 'Use a line range before s.'"
            ),
            "instruction": "Use :2,5s/old_var/new_var/g to rename within the specified line range.",
            "initial_text": (
                "# Function scope\n"
                "def process(old_var):\n"
                "    result = old_var * 2\n"
                "    old_var = result + 1\n"
                "    return old_var\n"
                "old_var = 'this should stay'"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "# Function scope\n"
                "def process(new_var):\n"
                "    result = new_var * 2\n"
                "    new_var = result + 1\n"
                "    return new_var\n"
                "old_var = 'this should stay'"
            ),
            "required_motions": [":s"],
            "required_sequence": None,
            "par": 22,
            "hints": [
                "Add a line range before s: :2,5s/old/new/g operates only on lines 2-5.",
                "Type :2,5s/old_var/new_var/g then Enter.",
                "Line 6 is outside the range and will not be changed.",
            ],
        },
        {
            "id": "c19_04",
            "type": "EditChallenge",
            "story": (
                "The final spire challenge: a list of items all need a prefix added "
                "using :norm — running Normal mode commands on a range of lines."
            ),
            "instruction": "Use :2,4norm I- to prepend '- ' to lines 2 through 4.",
            "initial_text": (
                "Shopping list:\n"
                "dragon scales\n"
                "phoenix feather\n"
                "void crystal\n"
                "Total items: 3"
            ),
            "initial_cursor": (0, 0),
            "target_cursor": None,
            "target_text": (
                "Shopping list:\n"
                "- dragon scales\n"
                "- phoenix feather\n"
                "- void crystal\n"
                "Total items: 3"
            ),
            "required_motions": [":norm"],
            "required_sequence": None,
            "par": 18,
            "hints": [
                ":norm runs Normal mode commands on each line in a range.",
                "I inserts at the start of the line in Normal mode trigger.",
                "Type :2,4norm I- <Esc> — but in :norm, just type :2,4norm I- (Esc is implicit at end).",
            ],
        },
    ],
}
