from objects import button
import constants
import pygame
import scene_manager


class ScreenManager:
    """
    A class to manage the game window and scene transitions.

    This class handles Pygame initialization, display settings, and delegates
    scene management to a SceneManager instance. It provides the main game loop
    and handles window events.

    Attributes:
        screen_width (int): The width of the screen in pixels (class variable).
        screen_height (int): The height of the screen in pixels (class variable).
        window (pygame.Surface): The main display surface/window.
        scene_manager (SceneManager): The manager responsible for handling game scenes.
    """

    screen_width: int = 0
    screen_height: int = 0

    def __init__(self) -> None:
        """
        Initializes the ScreenManager with Pygame settings and display configuration.

        Sets up a fullscreen window based on the current display resolution,
        initializes the SceneManager, and configures basic Pygame settings.
        """
        pygame.init()
        info: pygame.display.Info = pygame.display.Info()
        ScreenManager.screen_width = info.current_w
        ScreenManager.screen_height = info.current_h
        self.window: pygame.Surface = pygame.display.set_mode(
            (ScreenManager.screen_width, ScreenManager.screen_height), pygame.FULLSCREEN
        )
        self.exit_button = button.Button(
            (ScreenManager.screen_width - 100, 0),
            (100, 100),
            (169, 169, 169),
            (210, 210, 210),
            "x",
            constants.BLACK,
            50,
            0,
            -1
        )

        self.scene_manager: scene_manager.SceneManager = scene_manager.SceneManager()

    def working_loop(self) -> None:
        """
        Executes the main game loop.

        Handles system events, updates game scenes, and manages rendering.
        The loop continues indefinitely until the ESC key is pressed.

        Processes:
        - Event handling (including ESC key detection for exit)
        - Scene updates and rendering
        - Display buffer flipping
        """
        while True:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.dict["scancode"] == 41:  # ESC key scancode
                        return
                exit_button_update_result = self.exit_button.update(event)
                if exit_button_update_result == -1:
                    return
                self.scene_manager.update(event)
            self.scene_manager.update(None)
            self.window.fill(self.scene_manager.color)
            self.scene_manager.draw(self.window)
            self.exit_button.draw(self.window)
            pygame.display.flip()

    def close(self) -> None:
        """
        Cleans up Pygame resources and quits the application.

        Should be called when exiting the program to properly terminate
        all Pygame modules and release system resources.
        """
        pygame.quit()
