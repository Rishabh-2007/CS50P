from plates import is_valid

def test_too_short():
    assert is_valid("A") == False

def test_too_long():
    assert is_valid("ABCDEFG") == False

def test_starts_with_one_letter_one_number():
    assert is_valid("A1") == False

def test_starts_with_two_letters():
    assert is_valid("AB") == True

def test_starts_with_Numbers():
    assert is_valid("1A") == False
    assert is_valid("12AB") == False

def test_invalid_characters():
    assert is_valid("AB.CD") == False
    assert is_valid("AB,CD") == False
    assert is_valid("AB CD") == False
    assert is_valid("AB@CD") == False

def test_numbers_in_middle():
    assert is_valid("AB55CD") == False

def test_leading_zeros():
    assert is_valid("ABCD01") == False

def test_valid_plates():
    assert is_valid("ABCD12") == True
    assert is_valid("ABC123") == True
    assert is_valid("XXXYY") == True
    assert is_valid("DDFES5") == True
    assert is_valid("CS50") == True



