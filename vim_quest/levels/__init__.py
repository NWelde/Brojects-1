# levels/__init__.py
"""VimQuest level definitions - imports all chapters."""
from levels import chapter_01, chapter_02, chapter_03, chapter_04, chapter_05
from levels import chapter_06, chapter_07, chapter_08, chapter_09, chapter_10
from levels import chapter_11, chapter_12, chapter_13, chapter_14, chapter_15
from levels import chapter_16, chapter_17, chapter_18, chapter_19, chapter_20

ALL_CHAPTERS = [
    chapter_01.CHAPTER,
    chapter_02.CHAPTER,
    chapter_03.CHAPTER,
    chapter_04.CHAPTER,
    chapter_05.CHAPTER,
    chapter_06.CHAPTER,
    chapter_07.CHAPTER,
    chapter_08.CHAPTER,
    chapter_09.CHAPTER,
    chapter_10.CHAPTER,
    chapter_11.CHAPTER,
    chapter_12.CHAPTER,
    chapter_13.CHAPTER,
    chapter_14.CHAPTER,
    chapter_15.CHAPTER,
    chapter_16.CHAPTER,
    chapter_17.CHAPTER,
    chapter_18.CHAPTER,
    chapter_19.CHAPTER,
    chapter_20.CHAPTER,
]


def get_chapter(number: int) -> dict:
    """Get chapter by number (1-indexed)."""
    if 1 <= number <= len(ALL_CHAPTERS):
        return ALL_CHAPTERS[number - 1]
    return None
