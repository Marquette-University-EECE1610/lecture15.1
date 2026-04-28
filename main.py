from __future__ import annotations

import pygame

from controller import GameController
from model import FPS, SCREEN_HEIGHT, SCREEN_WIDTH, GameStateModel, ShipModel
from view import GameView

QUIT_EVENT_TYPE = int(getattr(pygame, "QUIT", 256))


def create_game() -> tuple[GameStateModel, ShipModel, GameController, GameView]:
    """Create the model, controller, and view objects for the game."""
    state = GameStateModel()
    ship = ShipModel(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    controller = GameController(state=state, ship=ship)
    view = GameView()
    return state, ship, controller, view


def create_window(width: int = SCREEN_WIDTH, height: int = SCREEN_HEIGHT) -> pygame.Surface:
    """Create and return the pygame display surface."""
    return pygame.display.set_mode((width, height))


def should_quit(events: list[pygame.event.Event]) -> bool:
    """Return True when a quit event is present."""
    for event in events:
        if event.type == QUIT_EVENT_TYPE:
            return True
    return False


def run(max_frames: int | None = None) -> None:
    """Run the game loop. max_frames allows short runs for tests."""
    pygame.display.init()
    pygame.display.set_caption("Asteroids V1")

    screen = create_window()
    clock = pygame.time.Clock()

    state, ship, controller, view = create_game()

    running = True
    dt_seconds = 0.0
    frame_count = 0

    while running:
        events = list(pygame.event.get())
        if should_quit(events):
            running = False
            continue

        keys = pygame.key.get_pressed()
        now_ms = pygame.time.get_ticks()

        controller.poll_and_apply(keys, now_ms, dt_seconds, SCREEN_WIDTH, SCREEN_HEIGHT)
        controller.update(dt_seconds, SCREEN_WIDTH, SCREEN_HEIGHT)

        view.render(screen, ship, state.bullets)
        pygame.display.flip()

        dt_seconds = clock.tick(FPS) / 1000.0
        frame_count += 1

        if max_frames is not None and frame_count >= max_frames:
            running = False

    pygame.display.quit()


if __name__ == "__main__":
    run()
