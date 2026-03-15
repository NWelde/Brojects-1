"""
VimQuest Player State — tracks progress, XP, HP, and unlocked motions.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Set
from config import MAX_HP, XP_STAR_1, XP_STAR_2, XP_STAR_3


@dataclass
class Player:
    name: str
    xp: int = 0
    hp: int = MAX_HP
    current_chapter: int = 1
    completed_chapters: List[int] = field(default_factory=list)
    stars: Dict[str, int] = field(default_factory=dict)  # challenge_id → 1/2/3
    unlocked_motions: Set[str] = field(default_factory=set)
    total_keystrokes: int = 0
    total_challenges: int = 0
    challenges_perfect: int = 0  # 3-star completions

    def __post_init__(self):
        # Always start with basic motions
        self.unlocked_motions.update(["h", "j", "k", "l", "Esc", ":", "?"])

    def add_xp(self, amount: int):
        self.xp += amount

    def lose_hp(self, amount: int):
        self.hp = max(0, self.hp - amount)

    def heal(self, amount: int):
        self.hp = min(MAX_HP, self.hp + amount)

    def is_alive(self) -> bool:
        return self.hp > 0

    def complete_challenge(self, challenge_id: str, keystrokes: int, par: int) -> dict:
        """
        Record challenge completion. Returns reward info.
        Par system: 3 stars = at or under par, 2 stars = ≤ par*1.5, 1 star = completed
        """
        self.total_challenges += 1
        self.total_keystrokes += keystrokes

        ratio = keystrokes / max(1, par)
        if ratio <= 1.0:
            stars = 3
            xp = XP_STAR_3
        elif ratio <= 1.5:
            stars = 2
            xp = XP_STAR_2
        else:
            stars = 1
            xp = XP_STAR_1

        if stars == 3:
            self.challenges_perfect += 1

        # Only update if improving
        prev_stars = self.stars.get(challenge_id, 0)
        if stars > prev_stars:
            self.stars[challenge_id] = stars
            self.add_xp(xp)
            xp_earned = xp
        else:
            xp_earned = 0

        return {
            "stars": stars,
            "xp_earned": xp_earned,
            "keystrokes": keystrokes,
            "par": par,
            "ratio": ratio,
        }

    def complete_chapter(self, chapter_num: int, motions_to_unlock: list):
        """Mark chapter as completed and unlock new motions."""
        if chapter_num not in self.completed_chapters:
            self.completed_chapters.append(chapter_num)
        if chapter_num >= self.current_chapter:
            self.current_chapter = chapter_num + 1
        for motion in motions_to_unlock:
            self.unlocked_motions.add(motion)
        self.heal(30)  # Regen HP per chapter

    def get_chapter_stars(self, chapter_num: int, chapter_data: dict) -> int:
        """Get total stars earned for a chapter (sum of challenge stars)."""
        total = 0
        for challenge in chapter_data.get("challenges", []):
            total += self.stars.get(challenge["id"], 0)
        return total

    def get_level(self) -> int:
        """Derive level from XP."""
        # Level thresholds: 0, 200, 500, 900, 1400, 2000, ...
        xp = self.xp
        level = 1
        threshold = 200
        increment = 300
        while xp >= threshold:
            xp -= threshold
            level += 1
            threshold = increment
            increment += 100
        return level

    def to_dict(self) -> dict:
        """Serialize to JSON-compatible dict."""
        return {
            "name": self.name,
            "xp": self.xp,
            "hp": self.hp,
            "current_chapter": self.current_chapter,
            "completed_chapters": self.completed_chapters,
            "stars": self.stars,
            "unlocked_motions": list(self.unlocked_motions),
            "total_keystrokes": self.total_keystrokes,
            "total_challenges": self.total_challenges,
            "challenges_perfect": self.challenges_perfect,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Player":
        """Deserialize from dict."""
        p = cls(name=data["name"])
        p.xp = data.get("xp", 0)
        p.hp = data.get("hp", MAX_HP)
        p.current_chapter = data.get("current_chapter", 1)
        p.completed_chapters = data.get("completed_chapters", [])
        p.stars = data.get("stars", {})
        p.unlocked_motions = set(data.get("unlocked_motions", ["h", "j", "k", "l"]))
        p.total_keystrokes = data.get("total_keystrokes", 0)
        p.total_challenges = data.get("total_challenges", 0)
        p.challenges_perfect = data.get("challenges_perfect", 0)
        return p
