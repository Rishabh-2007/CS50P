import pytest
from fuel import convert, gauge


def test_convert_whole():
    assert convert("1/1") == 100
    assert convert("0/1") == 0

def test_convert_half():
    assert convert("1/2") == 50
    assert convert("50/100") == 50


def test_convert_rounding():
    assert convert("1/3") == 33
    assert convert("2/3") == 67
    assert convert("29/100") == 29


def test_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_convert_value_error_nonnumeric():
    with pytest.raises(ValueError):
        convert("cat/cat")

def test_convert_negative():
    with pytest.raises(ValueError):
        convert("-1/4")
    with pytest.raises(ValueError):
        convert("1/-4")

def test_x_greater_than_y():
    with pytest.raises(ValueError):
        convert("5/4")


def test_gauge_empty():
    assert gauge(0) == "E"
    assert gauge(1) == "E"


def test_gauge_full():
    assert gauge(99) == "F"
    assert gauge(100) == "F"


def test_gauge_middle():
    assert gauge(2) == "2%"
    assert gauge(50) == "50%"
    assert gauge(98) == "98%"
