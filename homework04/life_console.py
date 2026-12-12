import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        border = "+" + "-" * self.life.cols + "+"
        screen.addstr(0, 0, border)
        for row in range(self.life.rows):
            screen.addstr(row + 1, 0, "|")
            screen.addstr(row + 1, self.life.cols + 1, "|")
        screen.addstr(self.life.rows + 1, 0, border)

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for row, cells in enumerate(self.life.curr_generation):
            screen.addstr(row + 1, 1, "".join("#" if cell else " " for cell in cells))

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.noecho()
            curses.cbreak()
            screen.keypad(True)
            screen.nodelay(True)
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.addstr(
                    self.life.rows + 2,
                    0,
                    f"Generation: {self.life.generations} (q to quit)",
                )
                screen.refresh()
                if screen.getch() == ord("q"):
                    break
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    break
                self.life.step()
                curses.napms(100)
        finally:
            screen.keypad(False)
            curses.nocbreak()
            curses.echo()
            curses.endwin()
