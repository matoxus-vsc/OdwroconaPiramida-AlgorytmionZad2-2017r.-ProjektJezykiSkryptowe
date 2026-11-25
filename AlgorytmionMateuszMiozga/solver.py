from dictionary import AnagramDictionary, get_signature

# Poprawne jednoliterowe słowa w języku polskim
POLISH_SINGLE_LETTER_WORDS: set[str] = {"a", "i", "o", "u", "w", "z"}


class PyramidSolver:
    """Rozwiązuje zadanie Odwróconej Piramidy metodą DFS z memoizacją."""

    def __init__(
        self,
        dictionary: AnagramDictionary,
        strict_single_letters: bool = False,
    ) -> None:
        """
        :param dictionary: Zindeksowany słownik wyrazów.
        :param strict_single_letters: Jeśli True, na samym dole piramidy akceptuje
            tylko poprawne polskie słowa 1-literowe (a, i, o, u, w, z).
            Jeśli False, dowolna pojedyncza litera z wyrazu 2-literowego kończy piramidę.
        """
        self.dictionary = dictionary
        self.strict_single_letters = strict_single_letters

    def _is_valid_single_letter(self, char: str) -> bool:
        if not self.strict_single_letters:
            return True
        return char.lower() in POLISH_SINGLE_LETTER_WORDS

    @staticmethod
    def _shorter_signatures(signature: str) -> list[str]:
        """Generuje unikalne sygnatury krótsze o 1 znak od podanej sygnatury."""
        seen: set[str] = set()
        result: list[str] = []
        for i in range(len(signature)):
            sub_sig = signature[:i] + signature[i + 1 :]
            if sub_sig not in seen:
                seen.add(sub_sig)
                result.append(sub_sig)
        return result

    def find_pyramid(self, start_word: str) -> list[str] | None:
        """
        Szuka jednej poprawnej ścieżki redukcji dla zadanego słowa.
        Zwraca listę słów od najdłuższego do 1-literowego lub None, jeśli nie istnieje.
        """
        word = start_word.strip().lower()
        if not word:
            return None

        if len(word) == 1:
            return [word] if self._is_valid_single_letter(word) else None

        if not self.dictionary.contains(word):
            return None

        # Zbiór sygnatur, z których na pewno nie da się zbudować piramidy (memoizacja)
        dead_ends: set[str] = set()

        def dfs(current_word: str) -> list[str] | None:
            # Warunek bazowy: słowo 2-literowe redukujemy do 1 litery
            if len(current_word) == 2:
                # Sprawdzamy najpierw polskie słowa 1-literowe (np. 'w' z 'we'),
                # żeby preferować naturalny wynik taki jak w przykładzie z zadania
                candidates = sorted(
                    current_word,
                    key=lambda c: c not in POLISH_SINGLE_LETTER_WORDS,
                )
                for char in candidates:
                    if self._is_valid_single_letter(char):
                        return [current_word, char]
                return None

            sig = get_signature(current_word)
            if sig in dead_ends:
                return None

            for next_sig in self._shorter_signatures(sig):
                if next_sig in dead_ends:
                    continue

                matching_words = self.dictionary.get_anagrams(next_sig)
                if not matching_words:
                    dead_ends.add(next_sig)
                    continue

                # Wszystkie anagramy o tej samej sygnaturze mają te same litery,
                # więc wystarczy przetestować ścieżkę dla pierwszego z nich
                sub_path = dfs(matching_words[0])
                if sub_path is not None:
                    return [current_word] + sub_path

            dead_ends.add(sig)
            return None

        return dfs(word)

    def find_all_pyramids(self, start_word: str, limit: int = 50) -> list[list[str]]:
        """Zwraca wiele możliwych piramid dla zadanego słowa (do podanego limitu)."""
        word = start_word.strip().lower()
        if len(word) < 2 or not self.dictionary.contains(word):
            return []

        results: list[list[str]] = []

        def dfs_all(current_word: str, current_path: list[str]) -> None:
            if len(results) >= limit:
                return

            if len(current_word) == 2:
                seen_chars: set[str] = set()
                for char in current_word:
                    if char not in seen_chars and self._is_valid_single_letter(char):
                        seen_chars.add(char)
                        results.append(current_path + [char])
                return

            sig = get_signature(current_word)
            for next_sig in self._shorter_signatures(sig):
                for next_word in self.dictionary.get_anagrams(next_sig):
                    dfs_all(next_word, current_path + [next_word])
                    if len(results) >= limit:
                        return

        dfs_all(word, [word])
        return results