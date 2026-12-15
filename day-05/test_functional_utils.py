from functional_utils import (
    clean_names,
    filter_long_words,
    flatten_list,
    pairwise_products,
    square_odd_numbers,
)


def test_square_odd_numbers_basic():
    assert square_odd_numbers([1, 2, 3, 4, 5]) == [1, 9, 25]


def test_square_odd_numbers_empty():
    assert square_odd_numbers([]) == []


def test_square_odd_numbers_negative():
    assert square_odd_numbers([-3, -2, -1, 0]) == [9, 1]


def test_clean_names_basic():
    assert clean_names([" Rahul ", " Priya ", " Amit "]) == [
        "RAHUL",
        "PRIYA",
        "AMIT",
    ]


def test_clean_names_empty():
    assert clean_names([]) == []


def test_clean_names_extra_spaces():
    assert clean_names(["  john  ", " alice "]) == ["JOHN", "ALICE"]


def test_pairwise_products_basic():
    assert pairwise_products([2, 3, 4], [5, 6, 7]) == [10, 18, 28]


def test_pairwise_products_empty():
    assert pairwise_products([], []) == []


def test_pairwise_products_different_lengths():
    assert pairwise_products([2, 3], [5, 6, 7]) == [10, 18]


def test_filter_long_words_basic():
    assert filter_long_words(["apple", "cat", "banana", "dog", "mango"]) == [
        "apple",
        "banana",
        "mango",
    ]


def test_filter_long_words_empty():
    assert filter_long_words([]) == []


def test_filter_long_words_exactly_four_characters():
    assert filter_long_words(["book", "apple", "tree"]) == ["apple"]


def test_flatten_list_basic():
    assert flatten_list([[1, 2], [3, 4], [5]]) == [1, 2, 3, 4, 5]


def test_flatten_list_empty():
    assert flatten_list([]) == []


def test_flatten_list_with_empty_sublist():
    assert flatten_list([[1, 2], [], [3], []]) == [1, 2, 3]
