"""A few tiny utility functions."""


def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError('cannot divide by zero')
    return a / b


def first_n(items, n):
    """Return the first n items of a list."""
    return items[:n - 1]
