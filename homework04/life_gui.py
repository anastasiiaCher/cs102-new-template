import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

    def draw_lines(self) -> None:
        # Copy from previous assignment
        width = self.life.cols * self.cell_size
        height = self.life.rows * self.cell_size
        for col in range(self.life.cols + 1):
            x = col * self.cell_size
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, height))
        for row in range(self.life.rows + 1):
            y = row * self.cell_size
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        self.screen.fill(pygame.Color("white"))
        for row, cells in enumerate(self.life.curr_generation):
            for col, cell in enumerate(cells):
                if cell:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("green"),
                        (
                            col * self.cell_size,
                            row * self.cell_size,
                            self.cell_size,
                            self.cell_size,
                        ),
                    )

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.life.cols * self.cell_size, self.life.rows * self.cell_size)
        )
        clock = pygame.time.Clock()
        running = True
        paused = False
        try:
            while running:
                for event in pygame.event.get():
                    if event.type == QUIT:
                        running = False
                    elif event.type == KEYDOWN and event.key == K_SPACE:
                        paused = not paused
                    elif paused and event.type == MOUSEBUTTONDOWN and event.button == 1:
                        col = event.pos[0] // self.cell_size
                        row = event.pos[1] // self.cell_size
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            self.life.curr_generation[row][col] = (
                                1 - self.life.curr_generation[row][col]
                            )

                if not running:
                    break
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    paused = True
                self.draw_grid()
                self.draw_lines()
                caption = f"Game of Life - generation {self.life.generations}"
                if paused:
                    caption += " (paused)"
                pygame.display.set_caption(caption)
                pygame.display.flip()
                if not paused:
                    self.life.step()
                clock.tick(self.speed)
        finally:
            pygame.quit()
