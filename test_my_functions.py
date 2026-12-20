import pytest
from my_penguin_functions import grams_to_kg, percent_difference


def test_grams_to_kg_converts_4000_g_to_4_kg():
    assert grams_to_kg(4000) == 4


def test_grams_to_kg_zero_is_zero():
    assert grams_to_kg(0) == 0


def test_percent_difference_ten_percent_bigger():
    assert percent_difference(110, 100) == pytest.approx(10)


def test_percent_difference_equal_values_is_zero():
    assert percent_difference(50, 50) == 0


def test_percent_difference_zero_reference_returns_none():
    assert percent_difference(5, 0) is None
