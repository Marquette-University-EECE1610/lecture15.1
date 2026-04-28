from __future__ import annotations

from dataclasses import dataclass, field
import math

BASE_FPS = 60.0

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

SHIP_ROTATION_SPEED_DEG = 240.0
SHIP_THRUST_ACCEL = 300.0
SHIP_DAMPING = 0.985
SHIP_MAX_SPEED = 360.0

BULLET_SPEED = 520.0
BULLET_RADIUS = 2
FIRE_COOLDOWN_MS = 180
MAX_BULLETS = 6


def wrap_value(value: float, minimum: float, maximum: float) -> float:
    """Wrap a value into the half-open range [minimum, maximum)."""
    span = maximum - minimum
    if span <= 0:
        raise ValueError("maximum must be greater than minimum")
    return ((value - minimum) % span) + minimum


def wrap_position(x: float, y: float, width: float, height: float) -> tuple[float, float]:
    """Wrap x and y positions around a rectangular play area."""
    wrapped_x = wrap_value(x, 0.0, width)
    wrapped_y = wrap_value(y, 0.0, height)
    return wrapped_x, wrapped_y


def angle_to_unit_vector(angle_degrees: float) -> tuple[float, float]:
    """Convert an angle in degrees into a unit direction vector."""
    radians = math.radians(angle_degrees)
    return math.cos(radians), math.sin(radians)


def clamp_magnitude(vx: float, vy: float, max_speed: float) -> tuple[float, float]:
    """Limit a vector's magnitude to max_speed while preserving direction."""
    speed = math.hypot(vx, vy)
    if speed <= max_speed or speed == 0.0:
        return vx, vy

    scale = max_speed / speed
    return vx * scale, vy * scale


def apply_damping(vx: float, vy: float, damping_per_frame: float, dt_seconds: float) -> tuple[float, float]:
    """Apply frame-based damping in a framerate-independent way."""
    if dt_seconds <= 0.0:
        return vx, vy

    damping_factor = damping_per_frame ** (dt_seconds * BASE_FPS)
    return vx * damping_factor, vy * damping_factor


def ship_nose_position(ship: "ShipModel", ship_size: float) -> tuple[float, float]:
    """Return the nose location for bullet spawning and rendering."""
    dir_x, dir_y = angle_to_unit_vector(ship.angle_degrees)
    return ship.x + dir_x * ship_size, ship.y + dir_y * ship_size


@dataclass
class ShipModel:
    x: float
    y: float
    vx: float = 0.0
    vy: float = 0.0
    angle_degrees: float = -90.0
    rotation_speed_deg: float = SHIP_ROTATION_SPEED_DEG
    thrust_accel: float = SHIP_THRUST_ACCEL
    damping: float = SHIP_DAMPING
    max_speed: float = SHIP_MAX_SPEED

    def update(
        self,
        thrusting: bool,
        rotate_left: bool,
        rotate_right: bool,
        dt_seconds: float,
        width: float,
        height: float,
    ) -> None:
        """Update the ship from controls and integrate movement."""
        if rotate_left:
            self.angle_degrees -= self.rotation_speed_deg * dt_seconds
        if rotate_right:
            self.angle_degrees += self.rotation_speed_deg * dt_seconds

        if thrusting:
            dir_x, dir_y = angle_to_unit_vector(self.angle_degrees)
            self.vx += dir_x * self.thrust_accel * dt_seconds
            self.vy += dir_y * self.thrust_accel * dt_seconds

        self.vx, self.vy = apply_damping(self.vx, self.vy, self.damping, dt_seconds)
        self.vx, self.vy = clamp_magnitude(self.vx, self.vy, self.max_speed)

        self.x += self.vx * dt_seconds
        self.y += self.vy * dt_seconds
        self.x, self.y = wrap_position(self.x, self.y, width, height)


@dataclass
class BulletModel:
    x: float
    y: float
    vx: float
    vy: float

    def is_off_screen(self, width: float, height: float) -> bool:
        """Return True when the bullet has left the play area."""
        return self.x < 0 or self.x > width or self.y < 0 or self.y > height

    def update(self, dt_seconds: float) -> None:
        """Advance bullet position."""
        self.x += self.vx * dt_seconds
        self.y += self.vy * dt_seconds


@dataclass
class GameStateModel:
    bullets: list[BulletModel] = field(default_factory=list)
    fire_cooldown_ms: int = FIRE_COOLDOWN_MS
    last_fire_time_ms: int | None = None

    def can_fire(self, now_ms: int) -> bool:
        """True when enough time has passed since the previous shot."""
        if self.last_fire_time_ms is None:
            return True
        return (now_ms - self.last_fire_time_ms) >= self.fire_cooldown_ms

    def spawn_bullet(self, ship: ShipModel, now_ms: int, bullet_speed: float = BULLET_SPEED) -> bool:
        """Spawn a bullet from the ship's nose if cooldown and bullet cap permit."""
        if not self.can_fire(now_ms):
            return False
        if len(self.bullets) >= MAX_BULLETS:
            return False

        nose_x, nose_y = ship_nose_position(ship, ship_size=16.0)
        dir_x, dir_y = angle_to_unit_vector(ship.angle_degrees)

        bullet_vx = ship.vx + dir_x * bullet_speed
        bullet_vy = ship.vy + dir_y * bullet_speed
        self.bullets.append(BulletModel(nose_x, nose_y, bullet_vx, bullet_vy))
        self.last_fire_time_ms = now_ms
        return True

    def update_bullets(self, dt_seconds: float, width: float, height: float) -> None:
        """Advance bullets and remove any that have left the screen."""
        for bullet in self.bullets:
            bullet.update(dt_seconds)
        self.bullets = [b for b in self.bullets if not b.is_off_screen(width, height)]
