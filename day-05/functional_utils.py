"""Provide reusable utilities for functional Python operations."""


def square_odd_numbers(nums: list[int]) -> list[int]:
    """Return the squares of all odd numbers.

    Args:
        nums: A list of integers.

    Returns:
        A list containing the squares of odd numbers.
    """
    return [n * n for n in nums if n % 2 != 0]


def clean_names(names: list[str]) -> list[str]:
    """Remove extra whitespace and convert names to uppercase.

    Args:
        names: A list of names as strings.

    Returns:
        A list of cleaned uppercase names.
    """
    return [name.strip().upper() for name in names]


def pairwise_products(a: list[int], b: list[int]) -> list[int]:
    """Multiply corresponding elements from two lists.

    Args:
        a: The first list of integers.
        b: The second list of integers.

    Returns:
        A list of products of corresponding elements.
    """
    return [x * y for x, y in zip(a, b)]


def filter_long_words(words: list[str]) -> list[str]:
    """Return words containing more than four characters.

    Args:
        words: A list of strings.

    Returns:
        A list containing words longer than four characters.
    """
    return [word for word in words if len(word) > 4]


def flatten_list(nested: list[list[int]]) -> list[int]:
    """Convert a nested list of integers into a flat list.

    Args:
        nested: A list containing multiple lists of integers.

    Returns:
        A single list containing all integers.
    """
    return [n for sublist in nested for n in sublist]
