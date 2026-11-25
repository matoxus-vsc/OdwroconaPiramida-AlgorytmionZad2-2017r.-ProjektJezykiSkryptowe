from collections import defaultdict
from pathlib import Path


def get_signature(word: str) -> str:
    """Zwraca posortowane alfabetycznie litery słowa (kanoniczny klucz anagramu)."""
    return "".join(sorted(word))


class AnagramDictionary:
    """Przechowuje słowa ze słownika zindeksowane według ich sygnatur anagramowych."""

    def __init__(self) -> None:
        self.words_set: set[str] = set()
        self.anagram_map: dict[str, list[str]] = defaultdict(list)

    @classmethod
    def from_file(cls, filepath: str | Path) -> "AnagramDictionary":
        """Wczytuje słownik z pliku tekstowego, obsługując najpopularniejsze kodowania."""
        path = Path(filepath)
        if not path.is_file():
            raise FileNotFoundError(f"Nie znaleziono pliku słownika: {path}")

        instance = cls()
        encodings = ("utf-8", "cp1250", "iso-8859-2")

        content: str | None = None
        for enc in encodings:
            try:
                content = path.read_text(encoding=enc)
                break
            except UnicodeDecodeError:
                continue

        if content is None:
            raise ValueError(f"Nie udało się odczytać pliku {path} w żadnym ze znanych kodowań.")

        for line in content.splitlines():
            word = line.strip().lower()
            if word:
                instance.add_word(word)

        return instance

    @classmethod
    def from_iterable(cls, words: list[str] | set[str]) -> "AnagramDictionary":
        """Tworzy słownik z kolekcji słów w pamięci (przydatne w testach jednostkowych)."""
        instance = cls()
        for word in words:
            cleaned = word.strip().lower()
            if cleaned:
                instance.add_word(cleaned)
        return instance

    def add_word(self, word: str) -> None:
        """Dodaje pojedyncze słowo do struktury słownika."""
        if word not in self.words_set:
            self.words_set.add(word)
            sig = get_signature(word)
            self.anagram_map[sig].append(word)

    def contains(self, word: str) -> bool:
        """Sprawdza, czy słowo znajduje się w słowniku."""
        return word.lower() in self.words_set

    def get_anagrams(self, signature: str) -> list[str]:
        """Zwraca listę wszystkich słów ze słownika pasujących do danej sygnatury."""
        return self.anagram_map.get(signature, [])