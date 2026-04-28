from __future__ import annotations

import unittest

from model import (
    MAX_BULLETS,
    GameStateModel,
    ShipModel,
    angle_to_unit_vector,
    apply_damping,
    clamp_magnitude,
    ship_nose_position,
    wrap_position,
    wrap_value,
)


class TestModelFunctions(unittest.TestCase):
    def test_wrap_value_wraps_positive(self) -> None:
        self.assertEqual(wrap_value(11.0, 0.0, 10.0), 1.0)

    def test_wrap_value_wraps_negative(self) -> None:
        self.assertEqual(wrap_value(-1.0, 0.0, 10.0), 9.0)

    def test_wrap_value_raises_on_invalid_range(self) -> None:
        with self.assertRaises(ValueError):
            wrap_value(1.0, 5.0, 5.0)

    def test_wrap_position_wraps_both_axes(self) -> None:
        x, y = wrap_position(1300.0, -5.0, 1280.0, 720.0)
        self.assertAlmostEqual(x, 20.0)
        self.assertAlmostEqual(y, 715.0)

    def test_angle_to_unit_vector(self) -> None:
        x, y = angle_to_unit_vector(0.0)
        self.assertAlmostEqual(x, 1.0)
        self.assertAlmostEqual(y, 0.0)

    def test_clamp_magnitude_limits_speed(self) -> None:
        vx, vy = clamp_magnitude(10.0, 0.0, 5.0)
        self.assertAlmostEqual(vx, 5.0)
        self.assertAlmostEqual(vy, 0.0)

    def test_apply_damping_reduces_velocity(self) -> None:
        vx, vy = apply_damping(100.0, 0.0, 0.9, 1.0 / 60.0)
        self.assertLess(vx, 100.0)
        self.assertEqual(vy, 0.0)

    def test_ship_nose_position_uses_angle(self) -> None:
        ship = ShipModel(x=10.0, y=10.0, angle_degrees=0.0)
        nose_x, nose_y = ship_nose_position(ship, ship_size=5.0)
        self.assertAlmostEqual(nose_x, 15.0)
        self.assertAlmostEqual(nose_y, 10.0)


class TestShipAndBullets(unittest.TestCase):
    def test_ship_update_applies_rotation_thrust_and_wrap(self) -> None:
        ship = ShipModel(x=1279.0, y=719.0, vx=100.0, vy=100.0, angle_degrees=0.0)
        ship.update(
            thrusting=True,
            rotate_left=False,
            rotate_right=True,
            dt_seconds=1.0,
            width=1280.0,
            height=720.0,
        )
        self.assertTrue(0.0 <= ship.x < 1280.0)
        self.assertTrue(0.0 <= ship.y < 720.0)
        self.assertGreater(ship.angle_degrees, 0.0)

    def test_game_state_can_fire_and_cooldown(self) -> None:
        state = GameStateModel(fire_cooldown_ms=180)
        self.assertTrue(state.can_fire(0))
        state.last_fire_time_ms = 100
        self.assertFalse(state.can_fire(200))
        self.assertTrue(state.can_fire(280))

    def test_spawn_bullet_respects_cooldown(self) -> None:
        state = GameStateModel(fire_cooldown_ms=180)
        ship = ShipModel(x=100.0, y=100.0, angle_degrees=0.0)

        created_now = state.spawn_bullet(ship, now_ms=0, bullet_speed=200.0)
        created_too_soon = state.spawn_bullet(ship, now_ms=100, bullet_speed=200.0)
        created_later = state.spawn_bullet(ship, now_ms=180, bullet_speed=200.0)

        self.assertTrue(created_now)
        self.assertFalse(created_too_soon)
        self.assertTrue(created_later)
        self.assertEqual(len(state.bullets), 2)

    def test_spawn_bullet_respects_cap(self) -> None:
        state = GameStateModel(fire_cooldown_ms=0)
        ship = ShipModel(x=100.0, y=100.0, angle_degrees=0.0)
        for i in range(MAX_BULLETS + 2):
            state.spawn_bullet(ship, now_ms=i, bullet_speed=100.0)
        self.assertEqual(len(state.bullets), MAX_BULLETS)

    def test_update_bullets_updates_positions(self) -> None:
        state = GameStateModel()
        ship = ShipModel(x=10.0, y=10.0, angle_degrees=0.0)
        state.spawn_bullet(ship, now_ms=0, bullet_speed=120.0)

        start_x = state.bullets[0].x
        state.update_bullets(dt_seconds=1.0, width=1280.0, height=720.0)

        self.assertNotEqual(state.bullets[0].x, start_x)

    def test_update_bullets_removes_off_screen(self) -> None:
        from model import BulletModel
        state = GameStateModel()
        # Bullet starting just off the right edge, moving further right
        state.bullets.append(BulletModel(x=1300.0, y=360.0, vx=100.0, vy=0.0))
        state.update_bullets(dt_seconds=0.1, width=1280.0, height=720.0)
        self.assertEqual(len(state.bullets), 0)

    def test_bullet_is_off_screen(self) -> None:
        from model import BulletModel
        self.assertTrue(BulletModel(x=-1.0, y=100.0, vx=0.0, vy=0.0).is_off_screen(1280.0, 720.0))
        self.assertTrue(BulletModel(x=100.0, y=800.0, vx=0.0, vy=0.0).is_off_screen(1280.0, 720.0))
        self.assertFalse(BulletModel(x=100.0, y=100.0, vx=0.0, vy=0.0).is_off_screen(1280.0, 720.0))


if __name__ == "__main__":
    unittest.main()
