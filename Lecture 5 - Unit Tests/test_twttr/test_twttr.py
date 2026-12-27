from twttr import shorten

def test_shorten_uppercase():
    assert shorten("RISHABH") == "RSHBH"

def test_shorten_lowercase():
    assert shorten("apple") == "ppl"

def test_shorten_spaces():
    assert shorten("This is CS50") == "Ths s CS50"

def test_shorten_Numbers():
    assert shorten("1234") == "1234"

def test_shorten_Punctuations():
    assert shorten(",.;!") == ",.;!"







