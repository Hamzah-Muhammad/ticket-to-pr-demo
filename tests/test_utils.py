from utils import add, divide, first_n


def test_add():
    assert add(2, 3) == 5


def test_divide():
    assert divide(10, 2) == 5


def test_first_n():
    assert first_n([1, 2, 3, 4, 5], 3) == [1, 2, 3]
