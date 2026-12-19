import pytest
from fixture import UserManager


@pytest.fixture #every time a test function that uses this fixture is called, a new instance of UserManager will be created and passed to the test function.
def user_manager():
    """Creates a fresh instance of UserManager before each test."""
    return UserManager()


def test_add_user(user_manager): #importing the fixture user_manager as an argument to the test function
    assert user_manager.add_user("john_doe", "john@example.com") == True
    assert user_manager.get_user("john_doe") == "john@example.com"


def test_add_duplicate_user(user_manager):
    user_manager.add_user("john_doe", "john@example.com")

    with pytest.raises(ValueError):
        user_manager.add_user("john_doe", "another@example.com")