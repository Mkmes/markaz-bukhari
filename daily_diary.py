from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass(frozen=True)
class Note:
    """A single diary note.

    Attributes
    ----------
    text: The note's content.
    mood: The writer's mood, free-form (defaults typically to Arabic "عادي").
    created_at: The timestamp when the note was created.
    """

    text: str
    mood: str
    created_at: datetime


class DailyDiary:
    def __init__(self) -> None:
        # قائمة المذكرات
        self.notes: List[Note] = []

    def add_note(self, text: str, mood: str = "عادي") -> int:
        """Add a new note and return its index.

        Parameters
        ----------
        text: The note body. Must be a non-empty string.
        mood: Optional mood string. Defaults to Arabic "عادي" ("normal").
        """
        if not isinstance(text, str) or text.strip() == "":
            raise ValueError("text must be a non-empty string")
        if not isinstance(mood, str) or mood.strip() == "":
            raise ValueError("mood must be a non-empty string")

        note = Note(text=text.strip(), mood=mood.strip(), created_at=datetime.now())
        self.notes.append(note)
        return len(self.notes) - 1

    def view_notes(self) -> List[Note]:
        """Return a snapshot list of all notes (oldest first)."""
        return list(self.notes)

    def search_notes(self, keyword: str) -> List[int]:
        """Search notes by keyword in text or mood and return matching indices.

        Matching is case-insensitive using ``str.casefold``.
        """
        if not isinstance(keyword, str) or keyword.strip() == "":
            return []

        needle = keyword.casefold().strip()
        matches: List[int] = []
        for index, note in enumerate(self.notes):
            if needle in note.text.casefold() or needle in note.mood.casefold():
                matches.append(index)
        return matches

    def delete_note(self, index: int) -> Note:
        """Delete a note by its index and return the removed note."""
        if not isinstance(index, int):
            raise TypeError("index must be an int")
        try:
            return self.notes.pop(index)
        except IndexError as exc:
            raise IndexError("note index out of range") from exc


if __name__ == "__main__":
    # اختبار سريع
    diary = DailyDiary()
    i1 = diary.add_note("بدأت يومي بفنجان قهوة.")
    i2 = diary.add_note("إنجاز مهمة العمل الرئيسية.", mood="سعيد")

    print("جميع المذكرات:")
    for idx, note in enumerate(diary.view_notes()):
        print(f"{idx}. [{note.created_at:%Y-%m-%d %H:%M}] ({note.mood}) {note.text}")

    print("\nنتائج البحث عن 'عمل':")
    for idx in diary.search_notes("عمل"):
        n = diary.view_notes()[idx]
        print(f"- {idx}. ({n.mood}) {n.text}")

    print("\nحذف أول مذكرة…")
    diary.delete_note(i1)
    print("عدد المذكرات الآن:", len(diary.view_notes()))
