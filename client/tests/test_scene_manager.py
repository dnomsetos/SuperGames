import pytest
import pygame
from unittest.mock import MagicMock, patch
from scene_manager import SceneManager

@pytest.fixture(autouse=True)
def init_pygame():
    pygame.init()
    pygame.font.init()
    yield
    pygame.quit()

@pytest.fixture
def scene_manager(mocker):
    # Мокируем создание окна, если оно используется в сценах
    mocker.patch('pygame.display.set_mode')
    return SceneManager()

def test_initialization(scene_manager):
    assert scene_manager.active_id == 0
    assert scene_manager.color == scene_manager.scenes[0].back_color

def test_update_with_scene_change(scene_manager, mocker):
    # Мокируем шрифты и методы сцен
    mocker.patch('pygame.font.Font')
    old_scene_id = 0
    new_scene_id = 1
    transition_data = {"score": 100}

    mock_old_scene = MagicMock()
    mock_new_scene = MagicMock()
    scene_manager.scenes[old_scene_id] = mock_old_scene
    scene_manager.scenes[new_scene_id] = mock_new_scene
    mock_old_scene.update.return_value = (new_scene_id, transition_data)

    scene_manager.update(None)
    assert scene_manager.active_id == new_scene_id
    mock_new_scene.prepare.assert_called_once_with(transition_data)