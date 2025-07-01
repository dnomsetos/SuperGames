import pytest
import pygame
from unittest.mock import MagicMock
from ..button import Button

@pytest.fixture(scope="session")
def pygame_init():
    pygame.init()
    pygame.font.init()
    yield
    pygame.quit()

@pytest.fixture
def test_surface(pygame_init):
    return pygame.Surface((800, 600))

@pytest.fixture
def default_button(pygame_init):
    return Button(
        pos=(100, 200),
        size=(300, 400),
        outer_color=(255, 0, 0),
        inner_color=(0, 255, 0),
        text="Test",
        text_color=(0, 0, 255),
        font_size=20,
        current_scene=1,
        next_scene=2,
    )

def test_button_initialization(default_button):
    assert default_button.outer.topleft == (100, 200)
    assert default_button.outer.size == (300, 400)
    assert default_button.inner.topleft == (110, 210)
    assert default_button.inner.size == (270, 370)

    assert default_button.button_text == "Test"
    assert default_button.outer_color == (255, 0, 0)
    assert default_button.inner_color == (0, 255, 0)
    assert default_button.text_color == (0, 0, 255)
    assert default_button.current_scene == 1
    assert default_button.next_scene == 2

def test_activate_deactivate_visuals(default_button):
    initial_inner_pos = default_button.inner.topleft
    initial_text_pos = (default_button.text_x, default_button.text_y)

    default_button._activate_visuals()
    assert default_button.inner.topleft == (initial_inner_pos[0] + 10, initial_inner_pos[1] + 10)
    assert (default_button.text_x, default_button.text_y) == (initial_text_pos[0] + 10, initial_text_pos[1] + 10)

    default_button._deactivate_visuals()
    assert default_button.inner.topleft == initial_inner_pos
    assert (default_button.text_x, default_button.text_y) == initial_text_pos

def test_update_hover_and_click(default_button, monkeypatch):
    monkeypatch.setattr(pygame.mouse, "get_pos", lambda: (150, 250))
    result = default_button.update(None)
    assert default_button.is_active is True
    assert result == 1

    mock_event = MagicMock()
    mock_event.type = pygame.MOUSEBUTTONDOWN
    mock_event.dict = {"button": 1}
    result = default_button.update(mock_event)
    assert result == 2

    monkeypatch.setattr(pygame.mouse, "get_pos", lambda: (0, 0))
    result = default_button.update(None)
    assert default_button.is_active is False
    assert result == 1

def test_draw_method(default_button, test_surface):
    test_surface.fill((0, 0, 0, 0))
    default_button.draw(test_surface)
    
    outer_pixel = test_surface.get_at((
        default_button.outer.x + 5,
        default_button.outer.y + 5
    ))
    assert outer_pixel[:3] == default_button.outer_color
    
    inner_pixel = test_surface.get_at((
        default_button.inner.x + 5,
        default_button.inner.y + 5
    ))
    assert inner_pixel[:3] == default_button.inner_color