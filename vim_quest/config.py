"""
VimQuest Configuration: Colors, constants, key codes.
"""
import curses

# Game metadata
GAME_TITLE = "VimQuest: Chronicles of the Editor Mage"
VERSION = "1.0.0"
SAVE_FILE = "~/.vimquest_save.json"
MIN_WIDTH = 120
MIN_HEIGHT = 30

# Key codes
KEY_ESC = 27
KEY_ENTER = ord('\n')
KEY_ENTER2 = ord('\r')
KEY_BACKSPACE = 127
KEY_CTRL_R = 18
KEY_CTRL_D = 4
KEY_CTRL_U = 21
KEY_CTRL_F = 6
KEY_CTRL_B = 2
KEY_CTRL_W = 23
KEY_CTRL_V = 22
KEY_CTRL_G = 7
KEY_CTRL_A = 1
KEY_CTRL_E = 5

# Color pair IDs
COLOR_NORMAL = 1
COLOR_INSERT = 2
COLOR_VISUAL = 3
COLOR_COMMAND = 4
COLOR_CURSOR = 5
COLOR_SELECTION = 6
COLOR_STORY = 7
COLOR_HINT = 8
COLOR_SUCCESS = 9
COLOR_FAIL = 10
COLOR_STATUS_NORMAL = 11
COLOR_STATUS_INSERT = 12
COLOR_STATUS_VISUAL = 13
COLOR_TITLE = 14
COLOR_HEADER = 15
COLOR_OBJECTIVE_DONE = 16
COLOR_OBJECTIVE_TODO = 17
COLOR_XP = 18
COLOR_HP = 19
COLOR_STAR = 20
COLOR_DIALOG = 21
COLOR_MUTED = 22
COLOR_TARGET = 23
COLOR_LINE_NUM = 24
COLOR_BOSS = 25

def init_colors():
    """Initialize all color pairs."""
    curses.start_color()
    curses.use_default_colors()

    # Try to use 256 colors
    try:
        # Editor colors
        curses.init_pair(COLOR_NORMAL, curses.COLOR_WHITE, -1)
        curses.init_pair(COLOR_INSERT, curses.COLOR_GREEN, -1)
        curses.init_pair(COLOR_VISUAL, curses.COLOR_CYAN, -1)
        curses.init_pair(COLOR_COMMAND, curses.COLOR_YELLOW, -1)
        curses.init_pair(COLOR_CURSOR, curses.COLOR_BLACK, curses.COLOR_WHITE)
        curses.init_pair(COLOR_SELECTION, curses.COLOR_BLACK, curses.COLOR_CYAN)
        # Story panel colors
        curses.init_pair(COLOR_STORY, curses.COLOR_CYAN, -1)
        curses.init_pair(COLOR_HINT, curses.COLOR_YELLOW, -1)
        curses.init_pair(COLOR_SUCCESS, curses.COLOR_GREEN, -1)
        curses.init_pair(COLOR_FAIL, curses.COLOR_RED, -1)
        # Status bar colors
        curses.init_pair(COLOR_STATUS_NORMAL, curses.COLOR_BLACK, curses.COLOR_GREEN)
        curses.init_pair(COLOR_STATUS_INSERT, curses.COLOR_BLACK, curses.COLOR_YELLOW)
        curses.init_pair(COLOR_STATUS_VISUAL, curses.COLOR_BLACK, curses.COLOR_CYAN)
        # UI chrome colors
        curses.init_pair(COLOR_TITLE, curses.COLOR_YELLOW, -1)
        curses.init_pair(COLOR_HEADER, curses.COLOR_WHITE, curses.COLOR_BLUE)
        curses.init_pair(COLOR_OBJECTIVE_DONE, curses.COLOR_GREEN, -1)
        curses.init_pair(COLOR_OBJECTIVE_TODO, curses.COLOR_WHITE, -1)
        curses.init_pair(COLOR_XP, curses.COLOR_YELLOW, -1)
        curses.init_pair(COLOR_HP, curses.COLOR_RED, -1)
        curses.init_pair(COLOR_STAR, curses.COLOR_YELLOW, -1)
        curses.init_pair(COLOR_DIALOG, curses.COLOR_MAGENTA, -1)
        curses.init_pair(COLOR_MUTED, curses.COLOR_BLACK, -1)
        curses.init_pair(COLOR_TARGET, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(COLOR_LINE_NUM, curses.COLOR_CYAN, -1)
        curses.init_pair(COLOR_BOSS, curses.COLOR_RED, -1)
    except Exception:
        pass  # Fall back to monochrome if colors fail

# XP rewards
XP_STAR_3 = 100   # par or under
XP_STAR_2 = 60    # par * 1.5
XP_STAR_1 = 30    # completed

# HP system
MAX_HP = 100
HP_REGEN_PER_CHAPTER = 30

# Vim modes
MODE_NORMAL = "NORMAL"
MODE_INSERT = "INSERT"
MODE_VISUAL = "VISUAL"
MODE_VISUAL_LINE = "V-LINE"
MODE_VISUAL_BLOCK = "V-BLOCK"
MODE_COMMAND = "COMMAND"
MODE_OPERATOR_PENDING = "PENDING"
MODE_REPLACE = "REPLACE"
