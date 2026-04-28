from __future__ import annotations

import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame

from controller import SPACE_KEY
from main import QUIT_EVENT_TYPE, create_game, create_window, run, should_quit

KEYDOWN_EVENT_TYPE = int(getattr(pygame, "KEYDOWN", 768))


class TestMainFunctions(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.display.init()

    @classmethod
    def tearDownClass(cls) -> None:
        pygame.display.quit()

    def test_create_game_returns_components(self) -> None:
        state, ship, controller, view = create_game()
        self.assertIsNotNone(state)
        self.assertIsNotNone(ship)
        self.assertIsNotNone(controller)
        self.assertIsNotNone(view)

    def test_create_window(self) -> None:
        surface = create_window(320, 240)
        self.assertEqual(surface.get_width(), 320)
        self.assertEqual(surface.get_height(), 240)

    def test_should_quit_true_on_quit_event(self) -> None:
        quit_event = pygame.event.Event(QUIT_EVENT_TYPE)
        self.assertTrue(should_quit([quit_event]))

    def test_should_quit_false_without_quit_event(self) -> None:
        key_event = pygame.event.Event(KEYDOWN_EVENT_TYPE, key=SPACE_KEY)
        self.assertFalse(should_quit([key_event]))

    def test_run_with_max_frames(self) -> None:
        run(max_frames=1)


if __name__ == "__main__":
    unittest.main()
