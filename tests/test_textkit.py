import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from textkit import word_count


def test_simple():
    assert word_count("hello world") == 2
