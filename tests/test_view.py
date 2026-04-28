from __future__ import annotations

import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame

from model import BulletModel, ShipModel
from view import GameView, draw_bullets, draw_ship, ship_points


class TestViewFunctions(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.display.init()

    @classmethod
    def tearDownClass(cls) -> None:
        pygame.display.quit()

    def test_ship_points_returns_triangle(self) -> None:
        ship = ShipModel(x=100.0, y=100.0, angle_degrees=0.0)
        points = ship_points(ship, ship_size=10.0)
        self.assertEqual(len(points), 3)

    def test_draw_ship_does_not_crash(self) -> None:
        ship = ShipModel(x=100.0, y=100.0)
        surface = pygame.Surface((200, 200))
        draw_ship(surface, ship)

        non_black_pixels = pygame.mask.from_threshold(surface, (255, 255, 255), (1, 1, 1)).count()
        self.assertGreater(non_black_pixels, 0)

    def test_draw_bullets_does_not_crash(self) -> None:
        bullets = [BulletModel(50.0, 50.0, 0.0, 0.0)]
        surface = pygame.Surface((200, 200))
        draw_bullets(surface, bullets)

        non_black_pixels = pygame.mask.from_threshold(surface, (255, 255, 255), (1, 1, 1)).count()
        self.assertGreater(non_black_pixels, 0)

    def test_game_view_render_draws_frame(self) -> None:
        view = GameView()
        ship = ShipModel(x=100.0, y=100.0)
        bullets = [BulletModel(50.0, 50.0, 0.0, 0.0)]
        surface = pygame.Surface((200, 200))

        view.render(surface, ship, bullets)

        non_black_pixels = pygame.mask.from_threshold(surface, (255, 255, 255), (1, 1, 1)).count()
        self.assertGreater(non_black_pixels, 0)


if __name__ == "__main__":
    unittest.main()
