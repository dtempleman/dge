from datetime import datetime
import numpy as np
import curses

from dge.game_loggers import GameLogger


class Renderer:

    def __init__(
        self, width: int = 10, height: int = 10, logger: GameLogger = None
    ) -> None:
        self.width: int = width
        self.height: int = height
        self.log_len = 5
        self.render_buffer = [
            [[] for _ in range(self.width)] for _ in range(self.height)
        ]
        self.logger = logger

    def init(self):
        self.window = curses.initscr()
        curses.noecho()
        self.start_time = datetime.now()

    def render(self, sprite: str, coords: np.ndarray):
        self.render_buffer[coords[1]][coords[0]].append(sprite)

    def clean_render_buffer(self):
        self.render_buffer = [
            [[] for _ in range(self.width)] for _ in range(self.height)
        ]

    def draw_logs(self):
        if self.logger:
            for i, message in enumerate(self.logger.log_stack):
                self.window.addstr(self.width + i + 1, 0, message)

    def draw_board(self):
        for x in range(len(self.render_buffer)):
            for y in range(len(self.render_buffer[x])):
                if len(self.render_buffer[x][y]) > 0:
                    self.window.addstr(y, x, "".join(self.render_buffer[x][y]))
                else:
                    self.window.addstr(y, x, ".")
        self.clean_render_buffer()

    def draw_time(self):
        log_buffer = 0
        if self.logger:
            log_buffer = len(self.logger.log_stack)

        self.window.addstr(
            self.width + log_buffer + 1,
            0,
            str(datetime.now() - self.start_time),
        )

    def draw(self):
        self.window.clear()
        self.draw_board()
        self.draw_logs()
        self.draw_time()
        self.window.refresh()

    def teardown(self):
        curses.nocbreak()
        curses.echo()
        curses.endwin()
