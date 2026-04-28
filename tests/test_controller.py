from __future__ import annotations

import unittest

from controller import (
    A_KEY,
    D_KEY,
    SPACE_KEY,
    UP_KEY,
    W_KEY,
    GameController,
    InputState,
    fire_when_requested,
    read_input_state,
)
from model import GameStateModel, ShipModel


class FakeKeys:
    def __init__(self, pressed: dict[int, bool] | None = None) -> None:
        self.pressed = pressed or {}

    def __getitem__(self, key: int) -> bool:
        return self.pressed.get(key, False)


class TestControllerFunctions(unittest.TestCase):
    def test_read_input_state_supports_wasd_and_arrows(self) -> None:
        keys = FakeKeys({A_KEY: True, UP_KEY: True, SPACE_KEY: True})
        state = read_input_state(keys)
        self.assertTrue(state.rotate_left)
        self.assertFalse(state.rotate_right)
        self.assertTrue(state.thrust)
        self.assertTrue(state.shoot)

    def test_fire_when_requested_false_without_shoot(self) -> None:
        model_state = GameStateModel()
        ship = ShipModel(x=10.0, y=10.0)
        did_fire = fire_when_requested(model_state, ship, False, now_ms=0, bullet_speed=100.0)
        self.assertFalse(did_fire)
        self.assertEqual(len(model_state.bullets), 0)

    def test_fire_when_requested_true_with_shoot(self) -> None:
        model_state = GameStateModel()
        ship = ShipModel(x=10.0, y=10.0)
        did_fire = fire_when_requested(model_state, ship, True, now_ms=0, bullet_speed=100.0)
        self.assertTrue(did_fire)
        self.assertEqual(len(model_state.bullets), 1)


class TestGameController(unittest.TestCase):
    def test_apply_input_updates_ship_and_shoots(self) -> None:
        model_state = GameStateModel()
        ship = ShipModel(x=100.0, y=100.0)
        controller = GameController(model_state, ship, bullet_speed=120.0)

        input_state = InputState(rotate_left=False, rotate_right=True, thrust=True, shoot=True)
        controller.apply_input(input_state, now_ms=0, dt_seconds=0.5, width=1280.0, height=720.0)

        self.assertEqual(len(model_state.bullets), 1)
        self.assertNotEqual(ship.vx, 0.0)

    def test_poll_and_apply_reads_keys(self) -> None:
        model_state = GameStateModel()
        ship = ShipModel(x=100.0, y=100.0)
        controller = GameController(model_state, ship, bullet_speed=120.0)

        keys = FakeKeys({D_KEY: True, W_KEY: True})
        controller.poll_and_apply(keys, now_ms=0, dt_seconds=0.5, width=1280.0, height=720.0)

        self.assertGreater(ship.angle_degrees, -90.0)

    def test_update_advances_bullets(self) -> None:
        model_state = GameStateModel()
        ship = ShipModel(x=100.0, y=100.0, angle_degrees=0.0)
        model_state.spawn_bullet(ship, now_ms=0, bullet_speed=50.0)
        start_x = model_state.bullets[0].x

        controller = GameController(model_state, ship, bullet_speed=50.0)
        controller.update(dt_seconds=1.0, width=1280.0, height=720.0)

        self.assertNotEqual(model_state.bullets[0].x, start_x)


if __name__ == "__main__":
    unittest.main()
