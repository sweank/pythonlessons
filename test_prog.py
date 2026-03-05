import pytest
from prog import add_ints


def test_add_ints_valid():
    assert add_ints(2, 3) == 5


def test_add_ints_invalid_type():
    with pytest.raises(TypeError, match="a и b должны быть целыми числами"):
        add_ints("2", 3)