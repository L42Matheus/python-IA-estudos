from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def load_solution_module():
    solution_path = Path(__file__).with_name("solution.py")
    spec = spec_from_file_location("solution", solution_path)
    module = module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module


solution = load_solution_module()


def test_count_words_returns_zero_for_empty_string():
    assert solution.countLetters("") == 0


def test_count_words_ignores_extra_spaces():
    assert solution.countLetters("  Python   para   IA  ") == 3


def test_count_words_counts_simple_sentence():
    assert solution.countLetters("Estudar Python todos os dias") == 5
