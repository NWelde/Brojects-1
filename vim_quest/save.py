"""
VimQuest Save/Load System — JSON persistence for player progress.
"""
import json
import os
from player import Player
from config import SAVE_FILE


def get_save_path() -> str:
    return os.path.expanduser(SAVE_FILE)


def save_game(player: Player) -> bool:
    """Save player state to JSON. Returns True on success."""
    try:
        path = get_save_path()
        with open(path, "w") as f:
            json.dump(player.to_dict(), f, indent=2)
        return True
    except Exception:
        return False


def load_game() -> Player | None:
    """Load player from save file. Returns None if no save exists."""
    path = get_save_path()
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r") as f:
            data = json.load(f)
        return Player.from_dict(data)
    except Exception:
        return None


def delete_save() -> bool:
    """Delete save file. Returns True on success."""
    path = get_save_path()
    try:
        if os.path.exists(path):
            os.remove(path)
        return True
    except Exception:
        return False


def save_exists() -> bool:
    return os.path.exists(get_save_path())
