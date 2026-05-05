import sys
from pathlib import Path


CURRENT_DIR = Path(__file__).parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))

from solution import count_words


def test_count_words_returns_zero_for_empty_string():
    assert count_words("") == 0


def test_count_words_ignores_extra_spaces():
    assert count_words("  Python   para   IA  ") == 3


def test_count_words_counts_simple_sentence():
    assert count_words("Estudar Python todos os dias") == 5
