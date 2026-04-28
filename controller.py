from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Sequence

import pygame

from model import BULLET_SPEED, GameStateModel, ShipModel

LEFT_KEY = int(getattr(pygame, "K_LEFT", 1073741904))
RIGHT_KEY = int(getattr(pygame, "K_RIGHT", 1073741903))
UP_KEY = int(getattr(pygame, "K_UP", 1073741906))
A_KEY = int(getattr(pygame, "K_a", 97))
D_KEY = int(getattr(pygame, "K_d", 100))
W_KEY = int(getattr(pygame, "K_w", 119))
SPACE_KEY = int(getattr(pygame, "K_SPACE", 32))


@dataclass
class InputState:
    rotate_left: bool
    rotate_right: bool
    thrust: bool
    shoot: bool


def read_input_state(keys: Sequence[bool]) -> InputState:
    """Map keyboard state into game actions, supporting arrows and WASD."""
    rotate_left = bool(keys[LEFT_KEY] or keys[A_KEY])
    rotate_right = bool(keys[RIGHT_KEY] or keys[D_KEY])
    thrust = bool(keys[UP_KEY] or keys[W_KEY])
    shoot = bool(keys[SPACE_KEY])
    return InputState(rotate_left=rotate_left, rotate_right=rotate_right, thrust=thrust, shoot=shoot)


def fire_when_requested(
    state: GameStateModel,
    ship: ShipModel,
    shoot_requested: bool,
    now_ms: int,
    bullet_speed: float,
) -> bool:
    """Try to fire when shoot is requested, including tap and hold behavior."""
    if not shoot_requested:
        return False
    return state.spawn_bullet(ship, now_ms, bullet_speed=bullet_speed)


class GameController:
    def __init__(self, state: GameStateModel, ship: ShipModel, bullet_speed: float = BULLET_SPEED) -> None:
        self.state = state
        self.ship = ship
        self.bullet_speed = bullet_speed

    def poll_and_apply(
        self,
        keys: Sequence[bool],
        now_ms: int,
        dt_seconds: float,
        width: float,
        height: float,
    ) -> None:
        """Read input and apply ship movement plus shooting."""
        input_state = read_input_state(keys)
        self.apply_input(input_state, now_ms, dt_seconds, width, height)

    def apply_input(
        self,
        input_state: InputState,
        now_ms: int,
        dt_seconds: float,
        width: float,
        height: float,
    ) -> None:
        """Apply an already-decoded input state to the model."""
        self.ship.update(
            thrusting=input_state.thrust,
            rotate_left=input_state.rotate_left,
            rotate_right=input_state.rotate_right,
            dt_seconds=dt_seconds,
            width=width,
            height=height,
        )
        fire_when_requested(self.state, self.ship, input_state.shoot, now_ms, self.bullet_speed)

    def update(self, dt_seconds: float, width: float, height: float) -> None:
        """Advance non-ship entities like bullets."""
        self.state.update_bullets(dt_seconds, width, height)
