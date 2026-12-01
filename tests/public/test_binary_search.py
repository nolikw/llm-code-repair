from examples.binary_search import binary_search


def test_middle():
    assert binary_search([1, 3, 5, 7, 9], 5) == 2


def test_first():
    assert binary_search([1, 3, 5, 7, 9], 1) == 0


def test_last():
    assert binary_search([1, 3, 5, 7, 9], 9) == 4


def test_not_found():
    assert binary_search([1, 3, 5, 7, 9], 6) == -1


def test_empty():
    assert binary_search([], 5) == -1


def test_single():
    assert binary_search([5], 5) == 0