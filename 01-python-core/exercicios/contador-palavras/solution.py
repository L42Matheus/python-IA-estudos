




def count_words(text: str) -> int:
    """Return the number of words in a text."""
    cleaned_text = text.strip()

    if not cleaned_text:
        return 0

    total = len(cleaned_text.split())

    return total
