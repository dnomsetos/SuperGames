import constants
import pygame
import window
from objects import button


class MenuScene:
    """
    Represents the main menu scene of the application.

    Displays a title and an interactive button to navigate to the snake game.
    Part of the scene management system, identified by scene_id = 0.

    Attributes:
        scene_id (int): Class-level constant identifying this scene (value = 0)
        font (pygame.font.Font): Font for rendering menu text
        score (int): Placeholder attribute (currently unused in implementation)
        text (pygame.Surface): Rendered "Main Menu" text surface
        button (button.Button): Interactive button to start the snake game
    """

    scene_id = 0

    def __init__(self):
        """
        Initialize menu components.

        Creates:
        - Large title text using Courier New font
        - Centered button with gray color scheme
        - Button configured to trigger transition to snake game (scene_id=1)
        """
        self.back_color = constants.WHITE
        self.font = pygame.font.SysFont("couriernew", 100)
        self.score = 0
        self.text = self.font.render("Main Menu", True, (0, 0, 0))
        self.snake_button = button.Button(
            (window.ScreenManager.screen_width // 3, window.ScreenManager.screen_height // 5),
            (window.ScreenManager.screen_width // 3, window.ScreenManager.screen_height // 10),
            (169, 169, 169),
            (210, 210, 210),
            "snake",
            constants.BLACK,
            window.ScreenManager.screen_height // 15,
            0,
            1,
        )
        self.teris_button = button.Button(
            (window.ScreenManager.screen_width // 3, 2 * window.ScreenManager.screen_height // 5),
            (window.ScreenManager.screen_width // 3, window.ScreenManager.screen_height // 10),
            (169, 169, 169),
            (210, 210, 210),
            "tetris",
            constants.BLACK,
            window.ScreenManager.screen_height // 15,
            0,
            3,
        )
        # self.finder_button = button.Button(
        #     (window.ScreenManager.screen_width // 3, 3 * window.ScreenManager.screen_height // 5),
        #     (window.ScreenManager.screen_width // 3, window.ScreenManager.screen_height // 10),
        #     (169, 169, 169),
        #     (210, 210, 210),
        #     "fighter",
        #     colors.black,
        #     window.ScreenManager.screen_height // 15,
        #     0,
        #     5,
        # )

    def update(self, event: pygame.event.Event) -> tuple:
        """
        Handle scene updates and event processing.

        Args:
            event (pygame.Event|None): Input event to process

        Returns:
            tuple: (target_scene_id, transition_data) based on button interaction
            Default: (0, 0) maintains current scene, button may return scene_id=1
        """
        snake_button_update_result = self.snake_button.update(event)
        tetris_button_update_result = self.teris_button.update(event)
        # finder_button_update_result = self.finder_button.update(event)
        return (max(snake_button_update_result, 
                    tetris_button_update_result), 0)

    def prepare(self, message: str) -> None:
        """
        Implementation of scene interface (no operation required for menu).

        Args:
            message: Unused parameter maintaining interface compatibility
        """
        pass

    def draw(self, screen: pygame.Surface) -> None:
        """
        Render menu components on the specified surface.

        Args:
            screen (pygame.Surface): The target surface for drawing operations

        Draws:
        - Interactive button centered horizontally
        - "Main Menu" text positioned at calculated coordinates
        """
        self.snake_button.draw(screen)
        self.teris_button.draw(screen)
        # self.finder_button.draw(screen)
        screen.blit(self.text, (window.ScreenManager.screen_width // 2 - 60 * 4.5, 50))
