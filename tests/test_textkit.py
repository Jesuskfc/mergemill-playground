import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import pytest
from textkit import word_count, camel_to_snake


def test_simple():
    assert word_count("hello world") == 2


@pytest.mark.parametrize(
    "name, expected",
    [
        ("userId", "user_id"),
        ("HTTPServerError", "http_server_error"),
        ("already_snake", "already_snake"),
        ("", ""),
        ("getHTTPResponse", "get_http_response"),
        ("User", "user"),
        ("parseHTML5", "parse_html5"),
        ("v2Api", "v2_api"),
    ],
)
def test_camel_to_snake(name, expected):
    assert camel_to_snake(name) == expected
