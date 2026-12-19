from main import get_wheather, divide
import pytest

def test_get_wheather():
    assert get_wheather(10) == "cold"
    assert get_wheather(30) == "hot"

def test_divide():
    with pytest.raises(ValueError,match="Cannot divide by zero"):
        divide(10,0)

