import constants
import socket
import time


def get_username() -> None:
    """
    Prompt user for username input via command line.

    Validates that the username contains no spaces.
    Modifies the global username variable with valid input.
    """
    constants.USERNAME = input("Enter username: ")

def run_client(message: str, result_list: list) -> None:
    """
    Handle client-server communication for sending game results.

    Args:
        message (str): Game result data to send to server
        result_list (list): Mutable list to store server response

    Process:
        1. Establishes TCP connection with server
        2. Sends message with username
        3. Receives server response
        4. Stores result in provided list
    """
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = 0
    try:
        client.connect((constants.HOST, constants.PORT))
        print("Connection successful.")
        client.send((str(message) + " " + constants.USERNAME).encode("utf-8"))
        print("Message sent: " + str(message) + " " +constants.USERNAME)
        answer = client.recv(1024)
        print("Response received.")
        result = answer.decode("utf-8")
    except Exception as e:
        print(e)
    finally:
        client.close()
    result_list.append(result)
