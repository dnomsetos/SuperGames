import constants
import pytest
from ..tetris import Score, NextBrick, TetrisGame
import pygame
import random
from unittest.mock import patch, Mock

@pytest.fixture(scope="module", autouse=True)
def pygame_init():
    pygame.init()
    yield
    pygame.quit()

@pytest.fixture
def score():
    return Score()

@pytest.fixture
def tetris_game():
    game = TetrisGame()
    game.blocks_color = [[None] * 10 for _ in range(20)]
    return game

def test_score_initialization(score):
    assert score.score == 0
    assert score.text.get_at((5, 5))[:3] == constants.WHITE

def test_score_increment(score):
    score.incr_score(5)
    assert score.score == 5
    score.incr_score(3)
    assert score.score == 8

def test_next_brick_initialization():
    with patch("random.randint") as mock_rand:
        mock_rand.side_effect = [3, 0, 4]
        brick = NextBrick()
        assert brick.id == 3
        assert brick.dir == 0
        assert brick.y == 4

def test_tetris_brick_can_leave(tetris_game):
    brick = TetrisGame.TetrisBrick()
    brick.id = 3
    brick.dir = 0
    brick.x = 0
    brick.y = 0
    assert brick.can_leave() is True

    tetris_game.blocks_color[0][0] = (0, 0, 0)
    assert brick.can_leave() is True

def test_tetris_brick_can_move_down(tetris_game):
    brick = TetrisGame.TetrisBrick()
    brick.x = 18
    assert brick.can_move_down() is False
    
    brick.x = 19
    assert brick.can_move_down() is False
