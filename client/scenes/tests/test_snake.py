import pytest
from ..snake import Field, Snake, Apple, Score, SnakeGame
import pygame
from unittest.mock import Mock
import os
import window

os.environ["SDL_VIDEODRIVER"] = "dummy"
pygame.init()
pygame.display.set_mode((1, 1))

@pytest.fixture
def field():
    return Field()

@pytest.fixture
def snake():
    Apple.can = [(i, j) for i in range(50) for j in range(50)]
    return Snake((0, 255, 0))

@pytest.fixture
def apple():
    Apple.can = [(i, j) for i in range(50) for j in range(50)]
    return Apple()

@pytest.fixture
def game():
    game = SnakeGame()
    game.prepare("")
    return game

def test_field_initialization(field):
    assert field.width == window.ScreenManager.screen_height - 2
    assert field.outer_part.width == field.width + 2

def test_snake_initial_position(snake):
    head = snake.positions[-1].get_indexes()
    assert head == (25, 25)

def test_snake_movement_right(snake):
    event = Mock()
    event.type = pygame.KEYDOWN
    event.dict = {"scancode": 79}
    Apple.can = [(i, j) for i in range(50) for j in range(50) if (i, j) != (25, 25)]
    snake.update(event)
    assert snake.positions[-1].get_indexes() == (25, 25)

def test_snake_collision_with_self(snake):
    Apple.can = []
    snake.positions.append(snake.SnakeSegment(25, 25, (0, 255, 0)))
    assert snake.update(None)[0] == 1

def test_apple_spawn_not_on_snake(game):
    game.snake.positions = [game.snake.SnakeSegment(10, 10, (0, 255, 0))]
    game.apple = Apple()
    assert (game.apple.x, game.apple.y) != (10, 10)

def test_score_increment_on_apple_eat(game):
    game.apple.x, game.apple.y = game.snake.positions[-1].get_indexes()
    game.update(None)
    assert game.score.score == 1

def test_game_over_on_wall_collision(snake):
    Apple.can = []
    snake.positions = [snake.SnakeSegment(-1, 0, (0, 255, 0))]
    assert snake.update(None)[0] == 1

def test_snake_elongation(snake):
    initial_length = len(snake.positions)
    snake.elongation()
    assert len(snake.positions) == initial_length + 1

def test_game_reset(game):
    game.snake.positions.append(game.snake.SnakeSegment(10, 10, (0, 255, 0)))
    game.prepare("")
    assert len(game.snake.positions) == 1