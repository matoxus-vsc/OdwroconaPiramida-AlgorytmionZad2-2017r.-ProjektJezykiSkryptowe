import unittest

from dictionary import AnagramDictionary
from formatter import format_pyramid
from solver import PyramidSolver


class TestInvertedPyramid(unittest.TestCase):
    def setUp(self) -> None:
        # Przykładowy mini-słownik zawierający słowa z treści zadania
        sample_words = [
            "chrząszcz",
            "ewa",
            "laweta",
            "lewa",
            "walet",
            "we",
        ]
        self.dictionary = AnagramDictionary.from_iterable(sample_words)
        self.solver = PyramidSolver(self.dictionary, strict_single_letters=True)

    def test_laweta_success(self) -> None:
        """Sprawdza poprawną redukcję słowa LAWETA zgodnie z przykładem z zadania."""
        path = self.solver.find_pyramid("LAWETA")
        self.assertIsNotNone(path)
        self.assertEqual(path, ["laweta", "walet", "lewa", "ewa", "we", "w"])

    def test_chrzaszcz_impossible(self) -> None:
        """Sprawdza słowo 'chrząszcz', dla którego redukcja jest niemożliwa."""
        path = self.solver.find_pyramid("chrząszcz")
        self.assertIsNone(path)

    def test_word_not_in_dictionary(self) -> None:
        """Słowo spoza słownika powinno zwrócić None."""
        path = self.solver.find_pyramid("nieistniejącesłowo")
        self.assertIsNone(path)

    def test_pyramid_formatting(self) -> None:
        """Sprawdza, czy piramida ma odpowiednią liczbę wierszy i strukturę."""
        path = ["laweta", "walet", "lewa", "ewa", "we", "w"]
        formatted = format_pyramid(path)
        lines = formatted.splitlines()
        self.assertEqual(len(lines), 6)
        self.assertEqual(lines[0], "L A W E T A")
        self.assertEqual(lines[-1].strip(), "W")


if __name__ == "__main__":
    unittest.main()