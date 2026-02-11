# AGENTS.md — LEGO SPIKE Prime Workspace Rules

## Project Overview

This is a LEGO SPIKE Prime robotics project. Code in `src/` runs on the SPIKE Prime Hub via MicroPython. The Hub is a microcontroller with limited memory — programs must be small, efficient, and use only integer math (no floats).

## Target Platform

- **Runtime:** MicroPython on LEGO SPIKE Prime Hub
- **Python dialect:** MicroPython (subset of Python 3). No pip packages, no standard-library modules beyond what the Hub provides.
- **Available modules:** `motor`, `motor_pair`, `runloop`, `color`, `color_sensor`, `color_matrix`, `force_sensor`, `distance_sensor`, `device`, `orientation`, and the `hub` package (`hub.port`, `hub.button`, `hub.light`, `hub.light_matrix`, `hub.motion_sensor`, `hub.sound`). Also `app` package submodules (`app.bargraph`, `app.display`, `app.linegraph`, `app.music`, `app.sound`).
- **Type stubs:** Located in `typings/`. These provide IntelliSense only — they are NOT deployed to the Hub.

## Coding Conventions

1. **No floats.** The Hub is optimized for `int`. Use milliseconds instead of fractional seconds (e.g., `500` not `0.5`). Motor velocities and degrees are always integers.
2. **Async pattern.** Programs that need sequential motor control must use `async def main()` with `await` and call `runloop.run(main())` at the bottom of the file.
3. **Constants at the top.** Port assignments, motor pair slots, and tuning values go at module level with UPPER_SNAKE_CASE names.
4. **Helper functions.** Wrap repeated motor/sensor operations (e.g., `move_forward`, `turn_right`) in small named functions for readability and reuse.
5. **Use `is` for color comparison.** Compare color sensor output with `color` module constants using `is`, e.g., `color_sensor.color(port.A) is color.RED`.
6. **Keep programs short.** The Hub has limited memory. Prefer simple, focused programs over monolithic ones.
7. **Awaitable vs. fire-and-forget.** Functions like `motor.run_for_degrees()` and `motor_pair.move_for_degrees()` return awaitables. Use `await` to run them sequentially; omit `await` to run them concurrently.
8. **`while True` loops** must include `await runloop.sleep_ms(1)` inside to yield to other coroutines.

## Project Structure

```text
├── AGENTS.md          # This file — workspace rules
├── README.md          # Project docs and setup
├── pyproject.toml     # Python tooling config (Pyright, Black)
├── .vscode/
│   └── settings.json  # Pylance / IntelliSense / Black formatter config
├── typings/           # .pyi stubs for SPIKE Prime modules (IntelliSense only)
│   ├── hub/
│   ├── app/
│   ├── motor/
│   ├── motor_pair/
│   ├── runloop/
│   ├── color/
│   ├── color_sensor/
│   ├── color_matrix/
│   ├── force_sensor/
│   ├── distance_sensor/
│   ├── device/
│   └── orientation/
├── src/               # Python programs that run on the Hub
│   ├── rye_bot.py                # Example robot program
│   └── follow_the_blue_line.py   # Line-following rover
└── docs/              # Notes and reference material
```

## Hardware Setup (Rye Bot)

- **Motor Pair 1 (rear wheels):** Left motor on port D, right motor on port C
- **Left Color Sensor:** Port A (front-left, used for line following)
- **Right Color Sensor:** Port E (front-right, used for line following)

## Code Quality Tools

- **Pyright** — type checking configured via `[tool.pyright]` in `pyproject.toml`. Python version set to 3.9 to match MicroPython on the Hub.
- **Black** — code formatter with 110 character line length. Configured via `[tool.black]` in `pyproject.toml`. Format-on-save is enabled in VS Code settings.

## Running Code on the Hub

This project uses the **LEGO SPIKE Prime / MINDSTORMS Robot Inventor Extension** (`PeterStaworworking.lego-spike-mindstorms-vscode`) VS Code extension to connect to the Hub and run programs.

### Extension Commands

- **LEGO Hub: Connect** — open serial connection to the Hub (USB or Bluetooth).
- **LEGO Hub: Run current file** — upload and execute the active editor file on the Hub.
- **LEGO Hub: Stop program** — stop the currently running program on the Hub.
- **LEGO Hub: Terminal** — open an interactive REPL terminal to the Hub for live commands and `print()` output.

> Access these from the Command Palette (`Cmd+Shift+P`) by typing "LEGO".

### Workflow

1. Write / edit code in `src/`.
2. IntelliSense is provided by the `typings/` stubs — use tab completion and hover docs.
3. Connect to the Hub via the extension (`LEGO Hub: Connect`).
4. Run the active file on the Hub (`LEGO Hub: Run current file`) or use the LEGO Hub Terminal for interactive testing.
5. Monitor `print()` output in the LEGO Hub Terminal.
6. Test on the physical robot. Iterate.

## Do NOT

- Do not add pip dependencies — nothing can be installed on the Hub.
- Do not edit files in `typings/` unless updating the API stubs.
- Do not use `time.sleep()` — use `time.sleep_ms()` (blocking) or `await runloop.sleep_ms()` (non-blocking) instead.
- Do not use `float` values in motor/sensor calls.
