import argparse
import sys
from pathlib import Path

from dictionary import AnagramDictionary
from formatter import format_pyramid
from solver import PyramidSolver


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Zadanie 2 - Odwrócona Piramida (Algorytmion)"
    )
    parser.add_argument(
        "word",
        nargs="?",
        help="Słowo początkowe do sprawdzenia (jeśli pominięte, uruchamia tryb interaktywny).",
    )
    parser.add_argument(
        "-d",
        "--dict",
        default="slownik.txt",
        help="Ścieżka do pliku słownika (domyślnie: slownik.txt).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Wymagaj, aby ostatnia pojedyncza litera była poprawnym polskim słowem (a, i, o, u, w, z).",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Wypisz wszystkie możliwe piramidy dla podanego słowa.",
    )
    return parser.parse_args()


def process_word(solver: PyramidSolver, word: str, show_all: bool) -> None:
    """Weryfikuje pojedyncze słowo i wypisuje wynik na ekran."""
    clean_word = word.strip()
    if not clean_word:
        return

    if not solver.dictionary.contains(clean_word):
        print(f"Dla słowa '{clean_word}' procedura nie jest możliwa (brak słowa w słowniku).")
        return

    if show_all:
        pyramids = solver.find_all_pyramids(clean_word)
        if not pyramids:
            print(f"Dla słowa '{clean_word}' ułożenie odwróconej piramidy NIE jest możliwe.")
        else:
            print(f"Znaleziono {len(pyramids)} rozwiązań dla słowa '{clean_word.upper()}':\n")
            for idx, path in enumerate(pyramids, start=1):
                print(f"--- Wariant {idx} ---")
                print(format_pyramid(path))
                print()
    else:
        path = solver.find_pyramid(clean_word)
        if path is None:
            print(f"Dla słowa '{clean_word}' ułożenie odwróconej piramidy NIE jest możliwe.")
        else:
            print(format_pyramid(path))


def main() -> int:
    args = parse_args()

    # Obsługa zarówno 'slownik.txt', jak i 'słownik.txt'
    dict_path = Path(args.dict)
    if not dict_path.is_file() and args.dict == "slownik.txt":
        alt_path = Path("słownik.txt")
        if alt_path.is_file():
            dict_path = alt_path

    try:
        print(f"Wczytywanie słownika z pliku '{dict_path}'...")
        dictionary = AnagramDictionary.from_file(dict_path)
        print(f"Wczytano {len(dictionary.words_set)} słów.\n")
    except Exception as e:
        print(f"Błąd: {e}", file=sys.stderr)
        return 1

    solver = PyramidSolver(dictionary, strict_single_letters=args.strict)

    if args.word:
        process_word(solver, args.word, args.all)
    else:
        print("Tryb interaktywny. Wpisz słowo i naciśnij Enter (lub 'q', aby zakończyć).")
        while True:
            try:
                user_input = input("\nPodaj słowo: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nKoniec programu.")
                break

            if user_input.lower() in {"q", "quit", "exit"}:
                break

            process_word(solver, user_input, args.all)

    return 0


if __name__ == "__main__":
    sys.exit(main())
