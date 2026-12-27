from bank import value

def test_value_hello():
    assert value("hello") == 0

def test_value_h():
    assert value("hi") == 20

def test_value_other():
    assert value("what's up!") == 100
    
def test_value_case_insensitive():
    assert value("HELLO") == 0
    assert value("Hello, there") == 0
    assert value("How are you?") == 20
