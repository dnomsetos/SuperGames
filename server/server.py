"""
Module for managing a Telegram bot and server that processes game results.

The bot provides an interface for requesting the latest game results of users.
The TCP server receives game session data and saves it to a file.
"""

import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import FSInputFile
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from config import BOT_TOKEN
import json
import socket
import threading

HOST = "0.0.0.0"
PORT = 8080
FILENAME = "data.json"
file_lock = threading.Lock()
dp = Dispatcher()

class SessionStates(StatesGroup):
    """Finite State Machine states for game sessions workflow."""
    waiting_username = State()
    waiting_game = State()

commands_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/start"), KeyboardButton(text="/help"), KeyboardButton(text="/getgames")],
        [KeyboardButton(text="/getusers"), KeyboardButton(text="/getsessions"), KeyboardButton(text="/getzip")]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

@dp.message(CommandStart())
async def command_start_handler(message: types.Message) -> None:
    """
    Handle the /start command.
    
    Args:
        message (types.Message): Incoming message object
    """
    await message.answer(f"Hello, {message.from_user.full_name}!", reply_markup=commands_keyboard)

@dp.message(Command("help"))
async def command_help_handler(message: types.Message) -> None:
    """
    Handle the /help command.
    
    Args:
        message (types.Message): Incoming message object
    """
    help_text = (
        "Available commands:\n"
        "/start - Show welcome message\n"
        "/help - Show this help message\n"
        "/getgames - List available games\n"
        "/getusers - Show registered users\n"
        "/getsessions - Get player's game sessions\n"
        "/getzip - Get .zip with game client\n"
    )
    await message.answer(help_text, reply_markup=commands_keyboard)

@dp.message(Command("getgames"))
async def command_getgames_handler(message: types.Message) -> None:
    """
    Handle the /getgames command.
    
    Args:
        message (types.Message): Incoming message object
    """
    await message.answer("List of available games:\n• snake\n• tetris", reply_markup=commands_keyboard)

@dp.message(Command("getusers"))
async def command_getusers_handler(message: types.Message) -> None:
    """
    Handle the /getusers command.
    
    Args:
        message (types.Message): Incoming message object
    """
    data = get_data()
    answer = "User list:\n" + "\n".join([f"• {user}" for user in data.keys()]) if data else "No users found"
    await message.answer(answer, reply_markup=commands_keyboard)

@dp.message(Command("getsessions"))
async def command_getsessions_handler(message: types.Message, state: FSMContext):
    """
    Initiate game sessions lookup process.
    
    Args:
        message (types.Message): Incoming message object
        state (FSMContext): Finite State Machine context
    """
    await message.answer("Input username:")
    await state.set_state(SessionStates.waiting_username)

@dp.message(SessionStates.waiting_username)
async def process_username(message: types.Message, state: FSMContext):
    """
    Process username input for sessions lookup.
    
    Args:
        message (types.Message): Incoming message object
        state (FSMContext): Finite State Machine context
    """
    await state.update_data(username=message.text.strip())
    await message.answer("Input game's name:")
    await state.set_state(SessionStates.waiting_game)

@dp.message(SessionStates.waiting_game)
async def process_game(message: types.Message, state: FSMContext):
    """
    Process game name input and display sessions.
    
    Args:
        message (types.Message): Incoming message object
        state (FSMContext): Finite State Machine context
    """
    user_data = await state.get_data()
    username = user_data['username']
    game = message.text.strip().lower()
    
    data = get_data()
    
    if username not in data or game not in data[username]:
        await message.answer(f"No sessions found for {username} in {game}", reply_markup=commands_keyboard)
    else:
        results = data[username][game]
        response = (
            f"Player: {username}\nGame: {game}\n"
            f"Total sessions: {len(results)}\n"
            f"Last 10 results: {', '.join(map(str, results[-10:]))}"
        )
        await message.answer(response, reply_markup=commands_keyboard)
    await state.clear()

@dp.message(Command("getzip"))
async def send_game(message: types.Message):
    """
    Handle the /getzip command to send game client.
    
    Args:
        message (types.Message): Incoming message object
    """
    file = FSInputFile("client.zip", filename="game_client.zip")
    await message.answer_document(document=file, reply_markup=commands_keyboard)

async def shutdown() -> None:
    """Gracefully shuts down the bot, closing storage."""
    await dp.storage.close()
    await dp.storage.wait_closed()


def start_bot() -> None:
    """Initializes and starts the Telegram bot in a new event loop."""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    try:
        loop.run_until_complete(dp.start_polling(bot, handle_signals=False))
    except KeyboardInterrupt:
        loop.run_until_complete(shutdown())
    finally:
        loop.close()
        print("Bot stopped")


def is_correct_format(message: str) -> bool:
    """
    Validates the format of the client message.

    Args:
        message (str): Message in 'score game username' format.

    Returns:
        bool: True if the format is correct, False otherwise.
    """
    try:
        parts = message.split()
        if len(parts) != 3:
            return False
        int(parts[0])
        return True
    except ValueError:
        return False


def add_session_result(message: str) -> bool:
    """
    Adds a game session result to the data file.

    Args:
        message (str): Message in 'score game username' format.

    Returns:
        bool: True if the write was successful, False otherwise.
    """
    with file_lock:
        try:
            score, game, username = message.split()
            score = int(score)
            try:
                with open(FILENAME, "r", encoding="utf-8") as file:
                    data = json.load(file)
            except FileNotFoundError:
                data = {}
            if username not in data:
                data[username] = {}
            if game not in data[username]:
                data[username][game] = []
            data[username][game].append(score)
            with open(FILENAME, "w", encoding="utf-8") as file:
                json.dump(data, file)
            return True
        except Exception as e:
            print(f"Write error: {e}")
            return False


def get_data() -> dict:
    """
    Reads and returns data from the file.

    Returns:
        Dict: Dictionary with users' game data.
    """
    with file_lock:
        try:
            with open(FILENAME, "r", encoding="utf-8") as file:
                return json.load(file)
        except Exception:
            return {}


def handle_client(client_socket: socket.socket, addr: tuple) -> None:
    """
    Handles client connections to the TCP server.

    Args:
        client_socket (socket.socket): Client connection socket.
        addr (tuple): Client (IP, port) tuple.
    """
    print(f"Client connected: {addr}.")
    try:
        data = client_socket.recv(1024)
        message = data.decode("utf-8")
        if is_correct_format(message):
            if add_session_result(message):
                client_socket.send("1".encode("utf-8"))
            else:
                client_socket.send("0".encode("utf-8"))
        else:
            client_socket.send("0".encode("utf-8"))
    except Exception as e:
        print(f"Error handling client {addr}: {e}")
    finally:
        client_socket.close()
    print(f"Client disconnected: {addr}.")



def run_server() -> None:
    """Starts the TCP server to receive game session data."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"Server started on {HOST}:{PORT}")
    try:
        while True:
            client_socket, addr = server.accept()
            client_thread = threading.Thread(
                target=handle_client,
                args=(client_socket, addr)
            )
            client_thread.start()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.close()


def start_server() -> None:
    """Entry point for starting the TCP server in a separate thread."""
    run_server()


if __name__ == "__main__":
    """
    Main execution block.
    Starts the TCP server and Telegram bot in parallel threads.
    """
    server_thread = threading.Thread(target=start_server, daemon=True)
    bot_thread = threading.Thread(target=start_bot, daemon=True)

    server_thread.start()
    bot_thread.start()
    print("Server and bot are running in background threads")

    try:
        while True:
            server_thread.join(timeout=1)
            bot_thread.join(timeout=1)
            if not server_thread.is_alive() and not bot_thread.is_alive():
                break
    except KeyboardInterrupt:
        print("Shutting down")
