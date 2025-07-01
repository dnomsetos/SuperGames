import pygame
from scenes import menu, snake, snake_results, tetris, tetris_results


class SceneManager:
    """
    Manages game scenes and coordinates scene transitions.

    Maintains a collection of scenes and handles their activation/deactivation.
    Controls scene updates and rendering delegation based on current active scene.

    Attributes:
        color (tuple): Background color used for the application (RGB tuple)
        scenes (dict): Dictionary mapping scene IDs to scene instances
        active_id (int): Currently active scene identifier
    """

    def __init__(self):
        """
        Initialize the SceneManager with default scenes and initial state.

        Creates scene instances for:
        - 0: Menu scene
        - 1: Snake game scene
        - 2: Snake game results scene
        Sets initial background color to white and activates the menu scene.
        """
        self.scenes = {
            0: menu.MenuScene(),
            1: snake.SnakeGame(),
            2: snake_results.SnakeResults(),
            3: tetris.TetrisGame(),
            4: tetris_results.TetrisResults()
        }
        self.active_id = 0
        self.color = self.scenes[self.active_id].back_color


    def update(self, event: pygame.event.Event) -> None:
        """
        Update the current active scene and handle scene transitions.

        Args:
            event (pygame.Event|None): Pygame event to process, can be None

        Processes:
        - Delegates event handling to active scene
        - Handles scene transitions if requested by current scene
        - Initializes new scenes with transition data when changing scenes

        The update result from scenes should be a tuple containing:
        (new_scene_id, transition_data)
        """
        update_result = self.scenes[self.active_id].update(event)
        if self.active_id != update_result[0]:
            self.active_id = update_result[0]
            self.color = self.scenes[self.active_id].back_color
            self.scenes[self.active_id].prepare(update_result[1])

    def draw(self, window: pygame.Surface) -> None:
        """
        Delegate drawing operations to the current active scene.

        Args:
            window (pygame.Surface): The main display surface to draw on
        """
        self.scenes[self.active_id].draw(window)
