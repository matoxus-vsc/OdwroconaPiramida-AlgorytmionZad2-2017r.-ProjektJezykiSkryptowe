def format_pyramid(path: list[str]) -> str:
    """Formatuje listę malejących słów jako wycentrowaną odwróconą piramidę."""
    if not path:
        return ""

    # Rozstrzelenie liter spacjami, np. "LAWETA" -> "L A W E T A"
    spaced_rows = [" ".join(word.upper()) for word in path]
    max_width = len(spaced_rows[0])

    centered_lines = [row.center(max_width).rstrip() for row in spaced_rows]
    return "\n".join(centered_lines)