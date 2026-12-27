from seasons import Calculator
from datetime import date

def test_initiate():
    valid_dob = Calculator(date(2005,3,12))
    assert valid_dob.dob.year == 2005
    assert valid_dob.dob.month == 3
    assert valid_dob.dob.day == 12
