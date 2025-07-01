import pygame
import window
import constants


class Button:
    """
    A customizable interactive button component for UI systems.

    Handles visual states, click detection, and scene transition logic.
    Features nested rectangles with hover-activated offset effects.

    Attributes:
        current_scene (int): Scene ID where this button resides
        next_scene (int): Target scene ID for button click transitions
        font (pygame.font.Font): Font used for button text
        button_text (str): Display text content
        text (pygame.Surface): Rendered text surface
        text_color (tuple): RGB color tuple for text
        outer (pygame.Rect): Main button rectangle
        inner (pygame.Rect): Secondary nested rectangle
        outer_color (tuple): RGB color for outer rectangle
        inner_color (tuple): RGB color for inner rectangle
        is_active (bool): Hover state tracking
    """

    def __init__(
        self,
        pos: tuple,
        size: tuple,
        outer_color: tuple,
        inner_color: tuple,
        text: str,
        text_color: tuple,
        font_size: int,
        current_scene: int,
        next_scene: int,
    ):
        """
        Initialize button geometry and visual properties.

        Args:
            pos: (x, y) position tuple for button origin
            size: (width, height) tuple for outer rectangle
            outer_color: RGB color for outer rectangle
            inner_color: RGB color for inner rectangle
            text: Display text content
            text_color: RGB color for text
            font_size: Point size for text rendering
            current_scene: Scene ID where button is located
            next_scene: Target scene ID on successful click
        """
        self.current_scene = current_scene
        self.next_scene = next_scene
        self.font = pygame.font.SysFont("couriernew", font_size)
        self.button_text = text
        self.text = self.font.render(text, True, text_color)
        self.text_color = text_color
        # Calculate centered text position with offset compensation
        self.text_x = (
            pos[0] + 10 + (size[0] - 30) / 2 - len(text) / 2 * font_size / 2 * 5 / 4
        )
        self.text_y = pos[1] + 10 + (size[1] - 30) / 2 - font_size / 2

        # Initialize rectangle geometries
        self.outer = pygame.Rect(pos[0], pos[1], size[0], size[1])
        self.inner = pygame.Rect(pos[0] + 10, pos[1] + 10, size[0] - 30, size[1] - 30)

        # Store geometric properties for hover calculations
        self.outer_x, self.outer_y = pos[0], pos[1]
        self.outer_size_x, self.outer_size_y = size[0], size[1]
        self.inner_x, self.inner_y = pos[0] + 10, pos[1] + 10
        self.inner_size_x, self.inner_size_y = size[0] - 30, size[1] - 30

        self.outer_color = outer_color
        self.inner_color = inner_color
        self.is_active = False

    def update(self, event: pygame.event.Event) -> int:
        """
        Update button state and handle interactions.

        Args:
            event: Pygame event object (can be None)

        Returns:
            int: next_scene if clicked while active, else current_scene

        Handles:
        - Hover detection with visual offset effects
        - Left mouse click detection
        - Dynamic text repositioning
        """
        mouse_pos = pygame.mouse.get_pos()
        # Hover detection
        if (
            self.outer_x <= mouse_pos[0] < self.outer_x + self.outer_size_x
            and self.outer_y <= mouse_pos[1] < self.outer_y + self.outer_size_y
        ):
            if not self.is_active:
                self._activate_visuals()
        else:
            if self.is_active:
                self._deactivate_visuals()

        # Click handling
        if event and event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_active and event.dict["button"] == 1:
                return self.next_scene
        return self.current_scene

    def draw(self, window: pygame.Surface) -> None:
        """
        Render button components on the specified surface.

        Args:
            window (pygame.Surface): Target surface for drawing operations

        Draws:
        - Outer rectangle
        - Inner offset rectangle
        - Centered text with position compensation
        """
        pygame.draw.rect(window, self.outer_color, self.outer)
        pygame.draw.rect(window, self.inner_color, self.inner)
        window.blit(self.text, (self.text_x, self.text_y))

    def _activate_visuals(self) -> None:
        """Internal method to handle hover activation effects."""
        self.is_active = True
        self.inner_x += 10
        self.inner_y += 10
        self.text_x += 10
        self.text_y += 10
        self.inner = pygame.Rect(
            self.inner_x, self.inner_y, self.inner_size_x, self.inner_size_y
        )
        self.text = self.font.render(self.button_text, True, self.text_color)

    def _deactivate_visuals(self) -> None:
        """Internal method to reset visual state after hover."""
        self.is_active = False
        self.inner_x -= 10
        self.inner_y -= 10
        self.text_x -= 10
        self.text_y -= 10
        self.inner = pygame.Rect(
            self.inner_x, self.inner_y, self.inner_size_x, self.inner_size_y
        )
        self.text = self.font.render(self.button_text, True, self.text_color)
