import pytest

from utils import add, divide, first_n


def test_add():
    assert add(2, 3) == 5


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError, match='cannot divide by zero'):
        divide(10, 0)


def test_first_n():
    assert first_n([1, 2, 3, 4, 5], 3) == [1, 2, 3]
