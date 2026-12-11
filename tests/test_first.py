import pytest

@pytest.fixture
def test_user():
    return {
        "phone": "77001234567",
        "password": "Test1234"
    }


def test_addition():
    result = 2 + 3
    assert result == 5


def test_subtraction():
    result = 10 - 4
    assert result == 6


def test_string():
    name = "ONAY"
    assert name == "ONAY"


@pytest.mark.parametrize("number, expected", [
    (5, True),
    (10, True),
    (0, False),
    (-3, False),
])
def test_positive_number(number, expected):
    assert (number > 0) == expected

def test_user_phone(test_user):
    assert test_user["phone"] == "77001234567"


def test_user_password(test_user):
    assert test_user["password"] == "Test1234"