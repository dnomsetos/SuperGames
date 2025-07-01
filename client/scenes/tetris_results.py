import client
import constants
import main
from objects import button
import pygame
import threading
import time
import window


class TetrisResults:
    """
    Displays post-game results for the snake game and handles data communication.

    Scene ID: 2 in the scene management system. Shows player score, communicates with
    a backend service, and provides navigation back to the main menu.

    Attributes:
        scene_id (int): Class-level scene identifier (value = 2)
        font (pygame.font.Font): Primary font for score display
        queries_font (pygame.font.Font): Secondary font for status messages
        waiting (pygame.Surface): "Please wait" status text surface
        error (pygame.Surface): Error message text surface
        button (button.Button): Navigation button to return to main menu
        text (pygame.Surface): Dynamically generated score display text
        result_list (list): Shared list for storing thread results
        query_thread (threading.Thread): Background thread for data fetching
    """

    scene_id = 4

    def __init__(self):
        """
        Initialize result screen components.

        Creates:
        - Fonts for different text elements
        - Status message surfaces
        - Centered return button configured for scene transition to main menu (scene_id=0)
        """
        self.back_color = constants.WHITE
        self.font = pygame.font.SysFont("couriernew", 80)
        self.queries_font = pygame.font.SysFont("couriernew", 40)
        self.waiting = self.queries_font.render("please wait", True, constants.BLACK)
        self.error = self.queries_font.render("no data recorded", True, constants.RED)
        self.button = button.Button(
            (window.ScreenManager.screen_width // 3, 300),
            (window.ScreenManager.screen_width // 3, 100),
            (169, 169, 169),
            (210, 210, 210),
            "back to main menu",
            constants.BLACK,
            40,
            4,
            0,
        )

    def update(self, event: pygame.event.Event) -> tuple:
        """
        Handle user input and scene transitions.

        Args:
            event (pygame.Event|None): Input event to process

        Returns:
            tuple: (target_scene_id, transition_data) based on button interaction
            Maintains current scene (2) unless button returns scene_id=0
        """
        button_update_result = self.button.update(event)
        return (button_update_result, 0)

    def prepare(self, message: str) -> None:
        """
        Prepare results display and initiate data fetching.

        Args:
            message (int): Final score from the snake game to display

        Creates:
        - Score text surface with dynamic value
        - Background thread for client-server communication
        - Shared result_list for thread synchronization
        """
        self.text = self.font.render("Your result:" + str(message), True, (0, 0, 0))
        self.result_list = []
        self.query_thread = threading.Thread(
            target=client.run_client,
            kwargs={
                "message": str(message) + " tetris",
                "result_list": self.result_list,
            },
        )
        self.query_thread.start()

    def draw(self, screen: pygame.Surface) -> None:
        """
        Render all scene components based on current state.

        Args:
            screen (pygame.Surface): Target surface for drawing operations

        Draws:
        - Score text at calculated position
        - Loading message while background thread is active
        - Return button and error message (if applicable) after thread completion
        """
        screen.blit(self.text, (window.ScreenManager.screen_width // 2 - 350, 100))
        if self.query_thread.is_alive():
            screen.blit(
                self.waiting, (window.ScreenManager.screen_width // 2 - 150, 300)
            )
        else:
            self.button.draw(screen)
            if self.result_list[0] == 0:
                screen.blit(
                    self.error, (window.ScreenManager.screen_width // 2 - 200, 500)
                )
