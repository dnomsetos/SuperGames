import pytest
from unittest.mock import MagicMock
import constants
from client import get_username, run_client
import socket

@pytest.fixture(autouse=True)
def reset_username():
    constants.USERNAME = ""

def test_get_username_valid_input(monkeypatch):
    monkeypatch.setattr('builtins.input', lambda _: "TestUser")
    get_username()
    assert constants.USERNAME == "TestUser"

def test_get_username_with_spaces(monkeypatch):
    monkeypatch.setattr('builtins.input', lambda _: "Invalid User")
    get_username()
    assert constants.USERNAME == "Invalid User"

@pytest.fixture
def mock_socket(mocker):
    mock = mocker.patch('client.socket.socket')
    mock_client = MagicMock()
    mock.return_value = mock_client
    return mock_client

def test_run_client_successful_communication(mock_socket):
    test_result_list = []
    constants.USERNAME = "User"
    
    run_client("test_data", test_result_list)
    
    mock_socket.connect.assert_called_with((constants.HOST, constants.PORT))
    mock_socket.send.assert_called_with(b"test_data User")
    mock_socket.recv.assert_called_with(1024)
    mock_socket.close.assert_called_once()
    assert len(test_result_list) == 1

def test_run_client_connection_error(mock_socket):
    mock_socket.connect.side_effect = Exception("Connection error")
    test_result_list = []
    
    run_client("test_data", test_result_list)
    
    assert len(test_result_list) == 1
    assert test_result_list[0] == 0

def test_message_format(mock_socket):
    constants.USERNAME = "TestUser"
    test_result_list = []
    
    run_client("game_result", test_result_list)
    
    expected_message = "game_result TestUser".encode("utf-8")
    mock_socket.send.assert_called_with(expected_message)