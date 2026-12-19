from db import save_user
# it should create db to test the code so we mock the sqlite3.connect method to avoid creating an actual database file during testing. This allows us to test the save_user function in isolation without side effects.

def test_save_user(mocker):
    mock_conn = mocker.patch("sqlite3.connect")
    mock_cursor = mock_conn.return_value.cursor.return_value

    save_user("Alice", 30)

    mock_conn.assert_called_once_with("users.db")
    mock_cursor.execute.assert_called_once_with(
        "INSERT INTO users (name, age) VALUES (?, ?)",
        ("Alice", 30)
    )