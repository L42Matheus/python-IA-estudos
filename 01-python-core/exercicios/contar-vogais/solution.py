def count_vowels(text: str) -> int:
    """Implement the exercise here."""

    vowels = "aeiouAEIOU"
    total = 0

    for char in text:
        if char in vowels:
            total += 1

    return total