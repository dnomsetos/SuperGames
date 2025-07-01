import constants
import pygame
import random
import time
import window


class Score:
    """Tracks and displays player score"""

    def __init__(self):
        """Initialize score display with default values"""
        self.font = pygame.font.SysFont("couriernew", 40)
        self.score = 0
        self.text = self.font.render("Score: 0", True, constants.WHITE)

    def incr_score(self, cnt) -> None:
        """Increment score and update display text"""
        self.score += cnt
        self.text = self.font.render("Score: " + str(self.score), True, constants.WHITE)

    def draw(self, window: pygame.Surface) -> None:
        """Draw score on specified surface"""
        window.blit(self.text, (50, 50))

class NextBrick:

    def __init__(self):
        NextBrick.id = random.randint(0, 6)
        NextBrick.dir = random.randint(0, len(TetrisGame.TetrisBrick.bricks[NextBrick.id]) - 1)
        NextBrick.y = random.randint(0, 9 - len(TetrisGame.TetrisBrick.bricks[NextBrick.id][NextBrick.dir][0]))  
        NextBrick.font = pygame.font.SysFont("couriernew", 40)
        NextBrick.text = NextBrick.font.render("Next brick:", True, constants.WHITE)  

    def draw(screen):
        left_top_x = (window.ScreenManager.screen_width + TetrisGame.width) / 2 + \
                     (window.ScreenManager.screen_width - TetrisGame.width) / 4 - 20
        left_top_y = window.ScreenManager.screen_height - TetrisGame.height / 5 - 50
        dy = dx = TetrisGame.width / 10
        screen.blit(NextBrick.text, (left_top_x - 80, left_top_y - 100))
        for x in range(len(TetrisGame.TetrisBrick.bricks[NextBrick.id][NextBrick.dir])):
            for y in range(len(TetrisGame.TetrisBrick.bricks[NextBrick.id][NextBrick.dir][0])):
                if TetrisGame.TetrisBrick.bricks[NextBrick.id][NextBrick.dir][x][y] == 1:
                    TetrisGame._draw_tetris_block(left_top_x + x * dx,
                                                  left_top_y + y * dy, 
                                                  left_top_x + (x + 1) * dx,
                                                  left_top_y + (y + 1) * dy,
                                                  TetrisGame.TetrisBrick.constants[NextBrick.id],
                                                  screen)

class TetrisGame:

    class TetrisBrick:

        bricks = [
            # I-brick
            [[[1, 1, 1, 1]], 
             
             [[1],
              [1], 
              [1], 
              [1]]],

            #J-brick
            [[[0, 1],
              [0, 1],
              [1, 1]],
              
             [[1, 0, 0],
              [1, 1, 1]],
              
             [[1, 1],
              [1, 0],
              [1, 0]],
             
             [[1, 1, 1],
              [0, 0, 1]]
            ],

            #L-brick
            [[[1, 0],
              [1, 0],
              [1, 1]],
              
             [[1, 1, 1],
              [1, 0, 0]],

             [[1, 1],
              [0, 1],
              [0, 1]],

             [[0, 0, 1],
              [1, 1, 1]]
            ],

            #O-brick
            [[[1, 1],
              [1, 1]]
            ],

            #S-brick
            [[[0, 1, 1],
              [1, 1, 0]],

             [[1, 0],
              [1, 1],
              [0, 1]],
            ],

            #T-brick
            [[[1, 1, 1],
              [0, 1, 0]],
              
             [[0, 1],
              [1, 1],
              [0, 1]],
             
             [[0, 1, 0],
              [1, 1, 1]],

             [[1, 0],
              [1, 1],
              [1, 0]]
            ],

            #Z-brick
            [[[1, 1, 0],
              [0, 1, 1]],
              
             [[0, 1],
              [1, 1],
              [1, 0]],
            ]
        ]

        constants = [
            constants.AQUA,
            constants.BLUE,
            constants.ORANGE,
            constants.YELLOW,
            constants.GREEN,
            constants.PURPLE,
            constants.RED
        ]

        def __init__(self):
            self.id = NextBrick.id
            self.dir = NextBrick.dir
            self.y = NextBrick.y
            self.x = 0
            self.color = TetrisGame.TetrisBrick.constants[self.id]
            self.last_update_time = time.time()     
            self.is_right_hold = False
            self.last_right_update = time.time()
            self.is_left_hold = False
            self.last_left_update = time.time()
            self.is_down_hold = False
            self.last_down_update = time.time()
            self.delay_time = 0.8 / (2**TetrisGame.level)

        def can_leave(self) -> bool:
            for x in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir])):
                    for y in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir][0])):
                        if TetrisGame.TetrisBrick.bricks[self.id][self.dir][x][y] == 1:
                            if self.x + x >= len(TetrisGame.blocks_color) or \
                                self.y + y >= len(TetrisGame.blocks_color[0]):
                                return False
                            if TetrisGame.blocks_color[self.x + x][self.y + y] is not None:
                                return False
            return True

        def can_move_down(self) -> bool:
            for x in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir])):
                for y in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir][0])):
                    if TetrisGame.TetrisBrick.bricks[self.id][self.dir][x][y] == 1:
                        if self.x + x + 1 == 20:
                            return False
                        if x + 1 == len(TetrisGame.TetrisBrick.bricks[self.id][self.dir]) or \
                            TetrisGame.TetrisBrick.bricks[self.id][self.dir][x + 1][y] == 0:
                            if TetrisGame.blocks_color[self.x + x + 1][self.y + y] is not None:
                                return False
            return True

        def clear_space(self):
            for x in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir])):
                for y in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir][0])):
                    if TetrisGame.TetrisBrick.bricks[self.id][self.dir][x][y] == 1:
                        TetrisGame.blocks_color[self.x + x][self.y + y] = None

        def fill_space(self):
            for x in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir])):
                for y in range(len(TetrisGame.TetrisBrick.bricks[self.id][self.dir][0])):
                    if TetrisGame.TetrisBrick.bricks[self.id][self.dir][x][y] == 1:
                        TetrisGame.blocks_color[self.x + x][self.y + y] = self.color

        def update(self, event) -> bool:
            if event is not None and event.type == pygame.KEYDOWN:
                if event.dict["scancode"] == 44:
                    self.clear_space()
                    self.dir += 1
                    self.dir %= len(TetrisGame.TetrisBrick.bricks[self.id])
                    if not self.can_leave():
                        self.dir += len(TetrisGame.TetrisBrick.bricks[self.id]) - 1
                        self.dir %= len(TetrisGame.TetrisBrick.bricks[self.id])
                    self.fill_space
                elif event.dict["scancode"] == 79:
                    self.is_right_hold = True
                    self.last_right_update = time.time() - 0.1
                    self.is_left_hold = False
                elif event.dict["scancode"] == 80:
                    self.is_left_hold = True
                    self.last_left_update = time.time() - 0.1
                    self.is_right_hold = False
                elif event.dict["scancode"] == 81:
                    self.is_down_hold = True
                    self.last_down_update = time.time() - 0.05
                return False
            if event is not None and event.type == pygame.KEYUP:
                if event.dict["scancode"] == 79:
                    self.is_right_hold = False
                elif event.dict["scancode"] == 80:
                    self.is_left_hold = False
                elif event.dict["scancode"] == 81:
                    self.is_down_hold = False
            if self.is_right_hold:
                if time.time() - self.last_right_update > 0.1:
                    self.last_right_update = time.time()
                    self.clear_space()
                    self.y += 1
                    if self.y + len(TetrisGame.TetrisBrick.bricks[self.id][self.dir][0]) == 11:
                        self.y -= 1
                    else:
                        if not self.can_leave():
                            self.y -= 1
                    self.fill_space()
            elif self.is_left_hold:
                if time.time() - self.last_left_update > 0.05:
                    self.last_left_update = time.time()
                    self.clear_space()
                    self.y -= 1
                    if self.y == -1:
                        self.y += 1
                    else:
                        if not self.can_leave():
                            self.y += 1
                    self.fill_space()
            elif self.is_down_hold:
                if time.time() - self.last_down_update > 0.04:
                    self.last_down_update = time.time()
                    self.last_update_time = time.time()
                    if not self.can_move_down():
                        return True
                    self.clear_space()
                    self.x += 1
                    self.last_down_update = time.time()
                    self.last_update_time = time.time()
                    TetrisGame.score.incr_score(1)
                    self.fill_space
                    return False
            if time.time() - self.last_update_time > self.delay_time:
                if not self.can_move_down():
                    return True
                self.clear_space()
                self.x += 1
                self.last_update_time = time.time()
            self.fill_space()
            return False

    scene_id = 3

    def _draw_tetris_block(left_top_x, left_top_y, right_bot_x, right_bot_y, color, screen):
        rect = pygame.Rect(
            left_top_x, left_top_y,
            right_bot_x - left_top_x - 1,
            right_bot_y - left_top_y - 1
        )
        pygame.draw.rect(screen, color, rect)
        rect = pygame.Rect(
            left_top_x, left_top_y,
            right_bot_x - left_top_x - 4,
            4
        )
        pygame.draw.rect(screen, constants.WHITE, rect)
        rect = pygame.Rect(
            left_top_x, left_top_y,
            4,
            right_bot_y - left_top_y - 4
        )
        pygame.draw.rect(screen, constants.WHITE, rect)

        rect = pygame.Rect(
            right_bot_x - 4, left_top_y + 4,
            4,
            right_bot_y - left_top_y - 4
        )
        pygame.draw.rect(screen, constants.DARK_BLUE, rect)
        rect = pygame.Rect(
            left_top_x + 4, right_bot_y - 4,
            right_bot_x - left_top_x - 4,
            4
        )
        pygame.draw.rect(screen, constants.DARK_BLUE, rect)

    def __init__(self):
        self.back_color = constants.BLACK
        TetrisGame.height = window.ScreenManager.screen_height
        TetrisGame.width = window.ScreenManager.screen_height / 2
        TetrisGame.height -= TetrisGame.height % 20
        TetrisGame.width -= TetrisGame.width % 20
        if TetrisGame.height + 5 > window.ScreenManager.screen_height:
            TetrisGame.height -= 20
        TetrisGame.left_top = ((window.ScreenManager.screen_width - self.width) / 2 + 3, 3)
        TetrisGame.outer_part = pygame.Rect(
            (window.ScreenManager.screen_width - self.width) / 2,
            0,
            TetrisGame.width + 5,
            TetrisGame.height + 5
        )
        TetrisGame.blocks_color = [[None] * 10 for i in range(20)]
        TetrisGame.level = 0
        TetrisGame.lines_burned = 0
        TetrisGame.next_brick = NextBrick()
        self.falling_brick = TetrisGame.TetrisBrick()
        TetrisGame.score = Score()

    def update(self, event):
        if self.falling_brick.update(event):
            result = 0
            for i in range(20):
                if None not in TetrisGame.blocks_color[i]:
                    result += 1
                    for j in range(i, 0, -1):
                        TetrisGame.blocks_color[j] = TetrisGame.blocks_color[j - 1].copy()
            if result != 0:
                self.score.incr_score(100 * 2**(result - 1))
            self.falling_brick = TetrisGame.TetrisBrick()
            self.next_brick = NextBrick()
            TetrisGame.lines_burned += result
            if TetrisGame.lines_burned >= 10:
                TetrisGame.lines_burned %= 10
                TetrisGame.level += 1
            if not self.falling_brick.can_leave():
                return (4, self.score.score)
        return (3, 0)

    def prepare(self, message):
        pass

    def draw(self, screen):
        pygame.draw.rect(screen, constants.WHITE, self.outer_part, 2)
        self.score.draw(screen)
        for i in range(20):
            y = TetrisGame.left_top[1] + i * TetrisGame.height / 20
            next_y = TetrisGame.left_top[1] + (i + 1) * TetrisGame.height / 20
            for j in range(10):
                if self.blocks_color[i][j] is None:
                    continue
                x = TetrisGame.left_top[0] + j * TetrisGame.width / 10
                next_x = TetrisGame.left_top[0] + (j + 1) * TetrisGame.width / 10
                TetrisGame._draw_tetris_block(x, y, next_x, next_y, self.blocks_color[i][j], screen)
        NextBrick.draw(screen)