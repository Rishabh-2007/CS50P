from um import count

def test_count():
    assert count("um") == 1
    assert count("um um ") == 2
    assert count("um um um") == 3
    assert count("yummy") == 0

def test_upper():
    assert count("UM") == 1
    assert count("uM") == 1
    assert count("YUMMY") == 0
    assert count("Yummy") == 0

def test_sentence():
    assert count("Um,Thanks for the book") == 1
    assert count("Thanks for the book") == 0
    assert count("Thanks for the book, Um Um Um") == 3
    assert count("UM Yummy, Thanks for the book, um") == 2
