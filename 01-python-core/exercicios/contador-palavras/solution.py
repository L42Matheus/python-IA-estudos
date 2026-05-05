
"""Return the number of words in a text."""
def countLetters(text: str) -> int:

    cleanedText = text.strip()
    if not cleanedText:
        return 0
    return len(cleanedText.split())