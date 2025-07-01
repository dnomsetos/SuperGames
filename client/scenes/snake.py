from collections import deque
import constants
import pygame
import random
import time
import window


class Field:
    """Manages the game field dimensions and visual representation"""

    def __init__(self):
        """Initialize playing field dimensions and positioning"""
        Field.width = Field.height = window.ScreenManager.screen_height
        Field.outer_part = pygame.Rect(
            (window.ScreenManager.screen_width - self.width) / 2,
            0,
            self.width,
            self.height,
        )
        Field.upper_left_corner = (
            (window.ScreenManager.screen_width - self.width) / 2 + 2,
            2,
        )
        Field.bottom_right_corner = (
            (window.ScreenManager.screen_width + self.width) / 2 - 2,
            self.height - 2,
        )
        Field.width -= 2
        Field.height -= 2
        Field.width_cells_count = 50
        Field.height_cells_count = 50

    def draw(self, window: pygame.Surface) -> None:
        """Draw field border on specified surface"""
        pygame.draw.rect(window, (0, 0, 0), self.outer_part, 2)


class Snake:
    """Manages snake behavior including movement, growth and collision detection"""

    class SnakeSegment:
        """Represents individual snake body segments"""

        def __init__(self, x, y, color):
            """
            Args:
                x (int): Grid X position
                y (int): Grid Y position
                color (tuple): RGB color tuple
            """
            self.indexes = (x, y)
            self.coords = (
                Field.width / Field.width_cells_count * x + Field.upper_left_corner[0],
                Field.height / Field.height_cells_count * y
                + Field.upper_left_corner[1],
            )
            self.segment = pygame.Rect(
                self.coords[0] + 1,
                self.coords[1] + 1,
                Field.width / Field.width_cells_count - 2,
                Field.height / Field.height_cells_count - 2,
            )
            self.color = color

        def get_indexes(self) -> tuple:
            """Return grid position of segment"""
            return self.indexes

        def draw(self, window: pygame.Surface) -> None:
            """Draw snake segment on specified surface"""
            pygame.draw.rect(window, self.color, self.segment)

    def __init__(self, color: tuple):
        """Initialize snake with starting position and movement parameters"""
        self.color = color
        self.positions = deque()
        self.positions.append(Snake.SnakeSegment(25, 25, color))
        Apple.can.remove((25, 25))
        self.timer = time.time()
        self.update_time = 0.2
        self.last_dir = 1
        self.ghost = (25, 25)
        #       0
        #       ∧
        #       |
        # 3 <-- S --> 1
        #       |
        #       ∨
        #       2

    def update(self, event: pygame.event.Event) -> tuple:
        """
        Handle snake movement and state updates

        Args:
            event: Pygame event for input handling

        Returns:
            tuple: (game_state, head_position)
            game_state: 1=playing, 2=game over
        """
        if event is not None and event.type == pygame.KEYDOWN:
            match event.dict["scancode"]:
                case 79:
                    self.last_dir = 1
                case 80:
                    self.last_dir = 3
                case 81:
                    self.last_dir = 2
                case 82:
                    self.last_dir = 0
        if time.time() - self.timer < self.update_time:
            return (1, self.positions[-1].get_indexes())
        self.timer = time.time()
        head = self.positions[-1].get_indexes()
        match self.last_dir:
            case 0:
                head = (head[0], head[1] - 1)
            case 1:
                head = (head[0] + 1, head[1])
            case 2:
                head = (head[0], head[1] + 1)
            case 3:
                head = (head[0] - 1, head[1])
        if (
            head[0] < 0
            or head[0] >= Field.width_cells_count
            or head[1] < 0
            or head[1] >= Field.height_cells_count
        ):
            return (2, (-1, -1))
        for segment in self.positions:
            if head == segment.get_indexes():
                return (2, (-1, -1))
        self.ghost = self.positions[0].get_indexes()
        Apple.can.append(self.ghost)
        Apple.can.remove(head)
        self.positions.popleft()
        self.positions.append(Snake.SnakeSegment(head[0], head[1], self.color))
        return (1, self.positions[-1].get_indexes())

    def elongation(self) -> None:
        """Increase snake length and adjust movement timing"""
        self.update_time *= 33
        self.update_time /= 34
        self.positions.appendleft(
            Snake.SnakeSegment(self.ghost[0], self.ghost[1], self.color)
        )

    def draw(self, window: pygame.Surface) -> None:
        """Draw snake on specified surface"""
        for segment in self.positions:
            segment.draw(window)


class Apple:
    """Manages apple placement and collision detection"""

    def __init__(self):
        """Place apple randomly in available grid cell"""
        new_pos = random.randint(0, len(Apple.can) - 1)
        self.x = Apple.can[new_pos][0]
        self.y = Apple.can[new_pos][1]
        self.apple = pygame.Rect(
            Field.width / Field.width_cells_count * self.x
            + Field.upper_left_corner[0]
            + 1,
            Field.height / Field.height_cells_count * self.y
            + Field.upper_left_corner[1]
            + 1,
            Field.width / Field.width_cells_count - 2,
            Field.height / Field.height_cells_count - 2,
        )

    def update(self, snake_head_pos: tuple) -> int:
        """
        Check for snake-apple collision

        Args:
            snake_head_pos (tuple): (x,y) grid position

        Returns:
            int: 1 if collision detected, 0 otherwise
        """
        if snake_head_pos == (self.x, self.y):
            return 1
        return 0

    def draw(self, window: pygame.Surface) -> None:
        """Draw apple on specified surface"""
        pygame.draw.rect(window, (255, 0, 0), self.apple)


class Walls:
    pass
    # TODO


class Score:
    """Tracks and displays player score"""

    def __init__(self):
        """Initialize score display with default values"""
        self.font = pygame.font.SysFont("couriernew", 40)
        self.score = 0
        self.text = self.font.render("Score: 0", True, (0, 0, 0))

    def incr_score(self) -> None:
        """Increment score and update display text"""
        self.score += 1
        self.text = self.font.render("Score: " + str(self.score), True, (0, 0, 0))

    def draw(self, window: pygame.Surface) -> None:
        """Draw score on specified surface"""
        window.blit(self.text, (50, 50))


class SnakeGame:
    """Main game scene coordinating all game components (scene_id=1)"""

    scene_id = 1

    def __init__(self):
        """Initialize new game instance with all components"""
        self.back_color = constants.WHITE
        self.field = Field()
        Apple.can = []
        for i in range(50):
            for j in range(50):
                Apple.can.append((i, j))
        self.snake = Snake((0, 255, 0))
        self.apple = Apple()
        self.walls = Walls()
        self.score = Score()

    def prepare(self, message: str) -> None:
        """Reset game state for new session"""
        self.field = Field()
        Apple.can = []
        for i in range(50):
            for j in range(50):
                Apple.can.append((i, j))
        self.snake = Snake((0, 255, 0))
        self.apple = Apple()
        self.walls = Walls()
        self.score = Score()

    def update(self, event: pygame.event.Event) -> tuple:
        """
        Update game state frame-by-frame

        Returns:
            tuple: (next_scene_id, current_score)
        """
        snake_update_result = self.snake.update(event)
        apple_update_result = self.apple.update(snake_update_result[1])
        if apple_update_result == 1:
            self.apple = Apple()
            self.snake.elongation()
            self.score.incr_score()
        return (snake_update_result[0], self.score.score)

    def draw(self, window: pygame.Surface) -> None:
        """Render all game components to specified surface"""
        self.field.draw(window)
        self.apple.draw(window)
        self.snake.draw(window)
        self.score.draw(window)
