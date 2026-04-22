import pytest
from sum_of_numbers import add, sub


def test_add():
    assert add(3, 6) == 9
    assert add(9, 3) == 12
    assert add(3, 7) == 10


def test_sub():
    assert sub(4, 9) == -5
    assert sub(8, 5) == 3
    assert sub(5, 2) == 3