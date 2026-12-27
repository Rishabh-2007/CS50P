from project import generate_account_number
from project import is_valid_pin
from project import validate_account
from project import find_user
from project import parse_amount

def test_generate_account_number():
    account_no = generate_account_number()
    assert len(account_no) == 9
    assert sum(c.isalpha() for c in account_no) == 4
    assert sum(c.isdigit() for c in account_no) == 4
    assert sum(c in "!@#$%^&*" for c in account_no) == 1
    assert generate_account_number({account_no}) != account_no


def test_is_valid_pin():
    assert is_valid_pin("1234") is True
    assert is_valid_pin("0123") is True
    assert is_valid_pin(1904) is True
    assert is_valid_pin("123") is False
    assert is_valid_pin("12345") is False
    assert is_valid_pin("12a4") is False
    assert is_valid_pin("") is False


def test_validate_account():
    good = {"name": "Ani", "age": 21, "email": "ani@example.com", "pin": "0123"}
    assert validate_account(good) == ""
    assert validate_account({**good, "age": 17}) != ""
    assert validate_account({**good, "pin": "12"}) != ""
    assert validate_account({**good, "email": "not-an-email"}) != ""
    assert validate_account({**good, "name": "   "}) != ""

def test_find_user():
    data = [
        {"accountNo": "abcd1234!", "pin": "0123", "balance": 0},
        {"accountNo": "wxyz5678@", "pin": 1904, "balance": 50},
    ]
    assert find_user(data, "abcd1234!", "0123") == data[0]
    assert find_user(data, "wxyz5678@", "1904") == data[1]
    assert find_user(data, "abcd1234!", "9999") is None
    assert find_user(data, "nope", "0123") is None
    assert find_user([], "abcd1234!", "0123") is None

def test_parse_amount():
    assert parse_amount("500") == 500
    assert parse_amount(" 42 ") == 42
    assert parse_amount("0") is None
    assert parse_amount("-5") is None
    assert parse_amount("abc") is None
    assert parse_amount("") is None
