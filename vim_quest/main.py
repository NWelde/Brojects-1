#!/usr/bin/env python3
"""
VimQuest: Chronicles of the Editor Mage
========================================
A terminal game to master vim motions — from hjkl to macros.

Usage:
    python main.py          # Start the game
    python main.py --help   # Show help
    python main.py --reset  # Delete save and start fresh
"""
import curses
import sys
import os
import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="VimQuest: Chronicles of the Editor Mage — Learn vim motions through adventure!",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Controls:
  Vim motions to play the game!
  ?       Show help overlay (current chapter motions)
  Esc     Pause menu / return to normal mode
  Ctrl-C  Quit immediately

Requirements:
  - Python 3.8+
  - Terminal size: 120x30 minimum
  - A terminal emulator (not Windows cmd)
        """
    )
    parser.add_argument("--reset", action="store_true", help="Delete save file and start fresh")
    parser.add_argument("--chapter", type=int, metavar="N", help="Jump directly to chapter N")
    parser.add_argument("--debug", action="store_true", help="Enable debug mode (show all motions)")
    return parser.parse_args()


def check_python_version():
    if sys.version_info < (3, 8):
        print("VimQuest requires Python 3.8 or later.")
        print(f"You have Python {sys.version}")
        sys.exit(1)


def check_terminal():
    """Basic terminal capability check before curses init."""
    if sys.platform == "win32":
        print("VimQuest requires a Unix terminal (Linux/macOS/WSL).")
        print("Windows cmd/PowerShell are not supported.")
        sys.exit(1)

    # Check TERM
    term = os.environ.get("TERM", "")
    if not term:
        os.environ["TERM"] = "xterm-256color"


def main_curses(stdscr, args):
    """Main entry point inside curses wrapper."""
    # Import here to avoid circular imports at module level
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

    from game import Game
    from save import delete_save, load_game

    if args.reset:
        delete_save()

    game = Game(stdscr)

    # If jumping directly to a chapter
    if args.chapter:
        from player import Player
        p = load_game()
        if p is None:
            p = Player(name="Cursor")
        # Unlock all chapters up to the requested one
        from levels import ALL_CHAPTERS
        for i in range(1, min(args.chapter, len(ALL_CHAPTERS) + 1)):
            from levels import get_chapter
            ch = get_chapter(i)
            if ch:
                p.complete_chapter(i, ch.get("motions_taught", []))
        game.player = p
        game.current_chapter_num = max(1, min(args.chapter, len(ALL_CHAPTERS)))
        game.current_challenge_idx = 0
        from game import STATE_STORY_INTRO
        game.state = STATE_STORY_INTRO

    game.run()


def main():
    check_python_version()
    args = parse_args()
    check_terminal()

    try:
        curses.wrapper(lambda stdscr: main_curses(stdscr, args))
    except KeyboardInterrupt:
        pass
    except Exception as e:
        # Restore terminal before printing error
        curses.endwin()
        print(f"\n[VimQuest Error] {e}")
        if args.debug:
            import traceback
            traceback.print_exc()
        print("\nIf this persists, try: python main.py --reset")
        sys.exit(1)

    print("\nThanks for playing VimQuest! May your keystrokes be swift.")


if __name__ == "__main__":
    main()
