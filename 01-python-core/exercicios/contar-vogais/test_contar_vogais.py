import sys
from pathlib import Path


CURRENT_DIR = Path(__file__).parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))

from solution import count_vowels


def test_count_vowels_returns_zero_for_empty_string():
    assert count_vowels("") == 0


def test_count_vowels_counts_lowercase_vowels():
    assert count_vowels("python e ia") == 4


def test_count_vowels_counts_uppercase_and_lowercase():
    assert count_vowels("AEIOU aeiou") == 10


def test_count_vowels_ignores_non_letters():
    assert count_vowels("123! xyz?") == 0
