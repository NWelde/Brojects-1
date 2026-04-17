"""
VimQuest Challenge Types and Victory Condition Validators.

Each challenge is a dict with keys:
  id: str           - unique identifier
  type: str         - challenge class name
  story: str        - story text shown with challenge
  instruction: str  - player-facing instruction
  initial_text: str - starting buffer content
  initial_cursor: tuple (row, col)
  target_cursor: tuple | None  - for movement challenges
  target_text: str | None      - for edit challenges
  required_motions: list | None - motions that MUST be used
  forbidden_motions: list | None - motions that cannot be used
  par: int           - expert keystroke count (for star rating)
  hints: list[str]   - list of hints (revealed progressively)
  allowed_attempts: int | None - None = unlimited
"""
from typing import Optional


class ChallengeResult:
    """Result of checking a challenge's victory condition."""
    def __init__(self, passed: bool, message: str = "", partial: bool = False):
        self.passed = passed
        self.message = message
        self.partial = partial  # partial progress (for multi-step)

    def __bool__(self):
        return self.passed


def check_movement(engine, challenge: dict) -> ChallengeResult:
    """Check if cursor reached the target position."""
    target = challenge.get("target_cursor")
    if target is None:
        return ChallengeResult(False, "No target defined")
    row, col = engine.get_cursor()
    tr, tc = target
    if row == tr and col == tc:
        return ChallengeResult(True, "Target reached!")
    return ChallengeResult(
        False,
        f"Cursor at ({row},{col}), need ({tr},{tc}). "
        f"{'Down' if tr > row else 'Up'} {abs(tr-row)} row(s), "
        f"{'Right' if tc > col else 'Left'} {abs(tc-col)} col(s)."
    )


def check_edit(engine, challenge: dict) -> ChallengeResult:
    """Check if buffer content matches target text."""
    target = challenge.get("target_text", "")
    current = engine.get_text()
    if current.strip() == target.strip():
        return ChallengeResult(True, "Buffer matches target!")
    # Count matching lines for partial feedback
    target_lines = target.strip().splitlines()
    current_lines = current.strip().splitlines()
    matching = sum(1 for a, b in zip(current_lines, target_lines) if a == b)
    total = max(len(target_lines), 1)
    return ChallengeResult(
        False,
        f"Not quite — {matching}/{total} lines match. Keep editing!",
        partial=(matching > 0)
    )


def check_specific_motion(engine, challenge: dict) -> ChallengeResult:
    """Check that required motions were used AND target reached/edit done."""
    required = set(challenge.get("required_motions", []))
    used = set(engine.get_used_motions())
    missing = required - used
    if missing:
        return ChallengeResult(
            False,
            f"You need to use: {', '.join(sorted(missing))}",
        )
    # Also check underlying goal
    if challenge.get("target_cursor") is not None:
        return check_movement(engine, challenge)
    if challenge.get("target_text") is not None:
        return check_edit(engine, challenge)
    return ChallengeResult(True, "Motion used successfully!")


def check_freeform(engine, challenge: dict) -> ChallengeResult:
    """Achieve end state by any means — checks text OR cursor."""
    if challenge.get("target_text") is not None:
        return check_edit(engine, challenge)
    if challenge.get("target_cursor") is not None:
        return check_movement(engine, challenge)
    return ChallengeResult(True, "Challenge complete!")


def check_sequence(engine, challenge: dict) -> ChallengeResult:
    """Check that motions were used in a specific order."""
    required_seq = challenge.get("required_sequence", [])
    used = engine.get_used_motions()
    # Check if required_seq appears as a subsequence of used
    si = 0
    for motion in used:
        if si < len(required_seq) and motion == required_seq[si]:
            si += 1
    if si >= len(required_seq):
        # Sequence found, also check end state
        if challenge.get("target_text"):
            return check_edit(engine, challenge)
        if challenge.get("target_cursor"):
            return check_movement(engine, challenge)
        return ChallengeResult(True, "Sequence executed!")
    remaining = required_seq[si:]
    return ChallengeResult(
        False,
        f"Use these motions next: {' → '.join(remaining)}"
    )


CHALLENGE_CHECKERS = {
    "MovementChallenge": check_movement,
    "EditChallenge": check_edit,
    "SpecificMotionChallenge": check_specific_motion,
    "FreeformChallenge": check_freeform,
    "SequenceChallenge": check_sequence,
}


def check_challenge(engine, challenge: dict) -> ChallengeResult:
    """Dispatch to the appropriate checker based on challenge type."""
    ctype = challenge.get("type", "FreeformChallenge")
    checker = CHALLENGE_CHECKERS.get(ctype, check_freeform)
    return checker(engine, challenge)


def get_hint(challenge: dict, attempt: int) -> Optional[str]:
    """Return a hint based on how many attempts have been made."""
    hints = challenge.get("hints", [])
    if not hints:
        return None
    # Reveal hints progressively
    idx = min(attempt // 3, len(hints) - 1)  # new hint every 3 attempts
    return hints[idx]


def compute_stars(keystrokes: int, par: int) -> int:
    """Compute star rating: 3=par or under, 2=par*1.5, 1=any completion."""
    if keystrokes <= par:
        return 3
    if keystrokes <= par * 1.5:
        return 2
    return 1
