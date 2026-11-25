import urllib.request
from pathlib import Path

# Aktywne źródła ze słownikami języka polskiego
DICT_URLS = [
    "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/pl/pl_50k.txt",
    "https://raw.githubusercontent.com/pl-dict/pl-dict/master/slowa.txt",
]

BASE_WORDS = [
    "laweta", "walet", "lewa", "ewa", "we",
    "chrząszcz",
    "palto", "lato", "lot", "to",
    "krata", "rata", "ara", "ar",
    "kosa", "osa", "as",
    "ulica", "lica", "cal", "al",
    "skarb", "krab", "bar", "ba",
    "algorytm", "komputer", "politechnika", "programowanie", "pszczoła",
]


def generate_dictionary(output_path: str = "slownik.txt") -> None:
    words: set[str] = set(BASE_WORDS)

    for url in DICT_URLS:
        print(f"Próba pobrania słownika z:\n{url}")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as response:
                content = response.read().decode("utf-8", errors="ignore")
                for line in content.splitlines():
                    parts = line.strip().split()
                    if not parts:
                        continue
                    # Pierwszy element w linii to słowo (odrzucamy ewentualne liczniki częstości)
                    w = parts[0].lower()
                    if len(w) >= 2 and w.isalpha():
                        words.add(w)
            print(f"Sukces! Pobrano bazę słów. Łączna liczba wyrazów: {len(words)}.")
            break
        except Exception as e:
            print(f"Nie udało się pobrać z tego adresu ({e}). Próbuję kolejny...")

    sorted_words = sorted(words)
    path = Path(output_path)
    path.write_text("\n".join(sorted_words) + "\n", encoding="utf-8")
    print(f"Zapisano plik '{path.resolve()}' ({len(sorted_words)} słów).")


if __name__ == "__main__":
    generate_dictionary()