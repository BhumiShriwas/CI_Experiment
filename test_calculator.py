from calculator import *

def test_add():
    assert add(2,3) == 6

def test_subtract():
    assert subtract(10,5) == 5

def test_multiply():
    assert multiply(4,6) == 24

def test_divide():
    assert divide(10,2) == 5