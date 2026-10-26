# ================================ IMPORTS ================================
from parser import normalise
# ================================ PARSER TESTS ================================

def test_dehyphenation():
    assert normalise("multi-\ntenant") == "multitenant"

def test_whitespaces():
    s = " a  \t  b  c \n\n\n\n x"
    assert normalise(s) == "a b c \n x"

def test_ligature():
    assert normalise("Air\ufb02ow") == "Airflow"

# ================================ TESTS ================================