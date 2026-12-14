from examples.maximum import maximum


def test_positive():
    assert maximum([1, 5, 3]) == 5


def test_negative():
    assert maximum([-3, -7, -2]) == -2


def test_zeros():
    assert maximum([0, 0, 0]) == 0
