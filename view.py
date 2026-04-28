from __future__ import annotations

import math
import pygame

from model import BULLET_RADIUS, BulletModel, ShipModel

BACKGROUND_COLOR = (0, 0, 0)
FOREGROUND_COLOR = (255, 255, 255)


def ship_points(ship: ShipModel, ship_size: float = 16.0) -> list[tuple[float, float]]:
    """Return triangle points for a ship facing angle_degrees."""
    nose_angle = math.radians(ship.angle_degrees)
    left_angle = math.radians(ship.angle_degrees + 140)
    right_angle = math.radians(ship.angle_degrees - 140)

    nose = (ship.x + math.cos(nose_angle) * ship_size, ship.y + math.sin(nose_angle) * ship_size)
    left = (
        ship.x + math.cos(left_angle) * ship_size * 0.8,
        ship.y + math.sin(left_angle) * ship_size * 0.8,
    )
    right = (
        ship.x + math.cos(right_angle) * ship_size * 0.8,
        ship.y + math.sin(right_angle) * ship_size * 0.8,
    )
    return [nose, left, right]


def draw_ship(
    surface: pygame.Surface,
    ship: ShipModel,
    color: tuple[int, int, int] = FOREGROUND_COLOR,
    ship_size: float = 16.0,
) -> None:
    """Draw the player ship as a white wireframe triangle."""
    pygame.draw.polygon(surface, color, ship_points(ship, ship_size), width=1)


def draw_bullets(
    surface: pygame.Surface,
    bullets: list[BulletModel],
    color: tuple[int, int, int] = FOREGROUND_COLOR,
    radius: int = BULLET_RADIUS,
) -> None:
    """Draw each bullet as a small filled circle."""
    for bullet in bullets:
        pygame.draw.circle(surface, color, (int(bullet.x), int(bullet.y)), radius)


class GameView:
    def render(self, surface: pygame.Surface, ship: ShipModel, bullets: list[BulletModel]) -> None:
        """Render one complete frame for the game state."""
        surface.fill(BACKGROUND_COLOR)
        draw_ship(surface, ship)
        draw_bullets(surface, bullets)
