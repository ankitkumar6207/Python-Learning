import pytest
from service import UserService, APIClient  # Assume this is in my_module.py
# we dont want to check for the api call class APIClient:
# thats why we are mocking the entire apiclient class and its method get_user_data. This way, we can test the UserService class in isolation without making actual API calls.

def test_get_username_with_mock(mocker):
    mock_api_client = mocker.Mock(spec=APIClient)  # Create a mock API client

    # Mock get_user_data to return a fake user
    mock_api_client.get_user_data.return_value = {
        "id": 1,
        "name": "Alice"
    }

    # we need to check mocks evertime wheather it is called or not 

    service = UserService(mock_api_client)  # Inject mock API client

    result = service.get_username(1)  # Call method that depends on the mock

    # Assertions
    assert result == "ALICE"  # Check if processing was done correctly
    mock_api_client.get_user_data.assert_called_once_with(1)  # Ensure correct API call