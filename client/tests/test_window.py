import pytest
import pygame
from unittest.mock import MagicMock, patch, call
from window import ScreenManager

@pytest.fixture
def screen_manager(mocker):
    mocker.patch('pygame.init')
    mocker.patch('pygame.display.Info', return_value=MagicMock(current_w=1280, current_h=720))
    mock_surface = MagicMock()
    mocker.patch('pygame.display.set_mode', return_value=mock_surface)
    mocker.patch('pygame.event.get')
    mocker.patch('pygame.quit')
    mocker.patch('scene_manager.SceneManager')
    mocker.patch('objects.button.Button')
    
    return ScreenManager()

def test_initialization(screen_manager):
    pygame.display.set_mode.assert_called_with((1280, 720), pygame.FULLSCREEN)
    assert isinstance(screen_manager.window, MagicMock)

def test_working_loop_esc_exit(screen_manager):
    mock_event = MagicMock()
    mock_event.type = pygame.KEYDOWN
    mock_event.dict = {"scancode": 41}
    pygame.event.get.return_value = [mock_event]
    
    screen_manager.working_loop()
    pygame.quit.assert_not_called()

def test_exit_button_click(screen_manager):
    screen_manager.exit_button.update.return_value = -1
    pygame.event.get.return_value = [MagicMock()]
    
    screen_manager.working_loop()
    screen_manager.exit_button.update.assert_called_once()

def test_close_method(screen_manager):
    screen_manager.close()
    pygame.quit.assert_called_once()