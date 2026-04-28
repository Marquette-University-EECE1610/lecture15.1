# Asteroids V1 Plan (MVC)

## Goal For First Version
Build a playable first version focused on:
- Ship movement
- Shooting

## Decisions Made
1. **Architecture**: Model-View-Controller (MVC)
2. **Movement model**: Classic Asteroids inertia
   - Rotate ship
   - Thrust in facing direction
   - Momentum/drift persists
3. **Shooting model**:
   - Tap to fire one bullet
   - Hold to auto-fire with a cooldown
4. **Screen boundaries**: Wrap around edges
5. **Controls**:
   - Rotation/Thrust: support both arrow keys and WASD
     - Left / A = rotate left
     - Right / D = rotate right
     - Up / W = thrust
   - Shoot: Space
6. **Bullet boundaries**: Bullets wrap around screen edges
7. **Fire cooldown**: 180 ms
8. **Bullet count cap**: No cap in v1
9. **Ship damping**: Moderate damping for easier control
10. **File organization**: One file per MVC layer plus `main.py`
  - `model.py`
  - `view.py`
  - `controller.py`
  - `main.py`
11. **Target frame rate**: 60 FPS
12. **V1 visuals**: Wireframe style (black background, white ship triangle, white bullets)

## Starter Constants (V1)
These are first-pass values to make the game feel playable at 60 FPS.

- `SCREEN_WIDTH = 1280`
- `SCREEN_HEIGHT = 720`
- `FPS = 60`

- `SHIP_ROTATION_SPEED_DEG = 240` (degrees per second)
- `SHIP_THRUST_ACCEL = 300` (pixels per second squared)
- `SHIP_DAMPING = 0.985` (velocity multiplier per frame)
- `SHIP_MAX_SPEED = 360` (pixels per second)

- `BULLET_SPEED = 520` (pixels per second)
- `BULLET_RADIUS = 2` (pixels)
- `FIRE_COOLDOWN_MS = 180`

## MVC Breakdown For V1
### Model
- `ShipModel`
  - Position, velocity, angle
  - Rotation speed, thrust acceleration, max speed (optional for v1)
  - Wrap-around logic
- `BulletModel`
  - Position, velocity, lifetime
  - Wrap-around logic
- `GameStateModel`
  - Active bullets list
  - Fire cooldown timer/state

### View
- `GameView`
  - Draw ship (simple triangle is enough for v1)
  - Draw bullets
  - Draw plain background

### Controller
- `InputController`
  - Map both arrow keys and WASD to actions
  - Space handling for tap and hold behavior
- `GameController`
  - Per-frame update loop
  - Apply input to ship movement
  - Spawn bullets according to cooldown rules
  - Advance and remove expired bullets

## Suggested Small Implementation Steps
1. Create `model.py`, `view.py`, `controller.py`, and `main.py` with basic wiring.
2. In `model.py`, implement `ShipModel` with rotation, thrust, inertia, wrap-around, and moderate damping.
3. In `model.py`, add `BulletModel` and `GameStateModel` (bullet list + cooldown timer).
4. In `controller.py`, implement input mapping for both Arrow keys and WASD, with Space shooting.
5. In `controller.py`, implement tap + hold firing behavior using 180 ms cooldown.
6. In `view.py`, draw ship and bullets.
7. In `main.py`, run the loop and connect update/render each frame.
8. Manual check: verify movement feel, wrap-around, and shooting behavior.

## Open Questions (To Decide Next)
- None right now. Core v1 behavior decisions are defined.
