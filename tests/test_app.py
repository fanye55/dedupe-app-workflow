import pytest
from app.app import dedupe_header

def test_dedupe_basic():
    assert dedupe_header(["id", "name", "id"]) == ["id", "name", "id.1"]
def test_dedupe_empty():
    assert dedupe_header([]) == []