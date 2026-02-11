# LEGO SPIKE Prime — Rye Bot

A Python robotics project for the LEGO SPIKE Prime Hub, developed in VS Code with full IntelliSense support.

## Quick Start

1. Open this folder in VS Code.
2. Install the **LEGO SPIKE Prime / MINDSTORMS Robot Inventor Extension** if you haven't already.
3. Connect your SPIKE Prime Hub via USB or Bluetooth.
4. Open the Command Palette (`Cmd+Shift+P`) → **LEGO Hub: Connect** to establish a connection.
5. Edit programs in `src/` — you'll get tab completion, hover docs, and signature help for every SPIKE module.
6. Run your program: open the file in the editor → Command Palette → **LEGO Hub: Run current file**.
7. Monitor output in the **LEGO Hub Terminal** panel.

## Prerequisites

- **LEGO SPIKE App** — for firmware updates and initial hub setup.
- **VS Code** with the **Pylance** extension (ships with the Python extension).
- **LEGO SPIKE Prime / MINDSTORMS Robot Inventor Extension** — VS Code extension that provides:
  - Serial connection to the Hub over USB or Bluetooth
  - One-command upload and run of Python files
  - Interactive REPL terminal (LEGO Hub Terminal) for live debugging
  - Stop/restart programs on the Hub
- A SPIKE Prime Hub connected via USB or Bluetooth.

### Running Programs

All commands are available via the Command Palette (`Cmd+Shift+P`):

| Command | What it does |
| --- | --- |
| **LEGO Hub: Connect** | Open connection to the Hub |
| **LEGO Hub: Run current file** | Upload and execute the active file on the Hub |
| **LEGO Hub: Stop program** | Stop the running program |
| **LEGO Hub: Terminal** | Open an interactive REPL to the Hub |

The **LEGO Hub Terminal** tab in VS Code's terminal panel shows all `print()` output from the Hub — use this for debugging.

## Project Structure

```text
├── src/               Python programs that run on the Hub
│   ├── *.py           lego spike scripts/apps
├── typings/           .pyi type stubs for all SPIKE Prime modules
│   ├── hub/           port, button, light, light_matrix, motion_sensor, sound
│   ├── app/           bargraph, display, linegraph, music, sound
│   ├── motor/         Individual motor control
│   ├── motor_pair/    Synchronized motor pair / drivebase control
│   ├── runloop/       Async run loop (run, sleep_ms, until)
│   ├── color/         Color constants (RED, BLUE, GREEN, etc.)
│   ├── color_sensor/  Color sensor readings
│   ├── color_matrix/  3x3 color matrix accessory
│   ├── force_sensor/  Force sensor readings
│   ├── distance_sensor/ Distance sensor readings and lights
│   ├── device/        Generic device info
│   └── orientation/   Orientation constants (UP, DOWN, LEFT, RIGHT)
├── docs/              Notes and reference material
├── .vscode/           VS Code / Pylance / Black formatter settings
├── pyproject.toml     Python tooling config (Pyright, Black)
├── AGENTS.md          Coding conventions and workspace rules
└── README.md          This file
```

## Hardware Setup (Rye Bot)

| Component | Port | Notes |
| --- | --- | --- |
| Left rear motor | D | Part of motor pair PAIR_1 |
| Right rear motor | C | Part of motor pair PAIR_1 |
| Color Sensor | A | Left-side, used for line following |

## IntelliSense & Code Quality

The `typings/` directory contains `.pyi` stub files for every SPIKE Prime Python module. This gives you:

- **Tab completion** — type `motor.` or `light_matrix.` and see all available functions and constants.
- **Hover documentation** — hover any function for parameter docs, return types, and usage examples.
- **Signature help** — see parameter names, types, and default values as you type.
- **Error checking** — Pylance flags typos, wrong argument types, and missing imports.

These stubs are generated from the [official SPIKE Prime Python documentation](https://spike.legoeducation.com/prime/modal/help/lls-help-python). They are for editor support only and are **not** uploaded to the Hub.

### Code Formatting

**Black** is configured as the default Python formatter (110 character line length, Python 3.9 target). Format-on-save is enabled. All settings are in `pyproject.toml`.

## Writing Programs

Programs run on MicroPython on the SPIKE Prime Hub. Key rules:

- **No floats** — use integers only. Use milliseconds instead of fractional seconds.
- **Async pattern** — for sequential motor control, use `async def main()` + `await` + `runloop.run(main())`.
- **Small and focused** — the Hub has limited memory. Keep programs modular.
- **Debug with `print()`** — output appears in the Hub console.

See [AGENTS.md](AGENTS.md) for the full set of coding conventions.

## API Reference

Full documentation: <https://spike.legoeducation.com/prime/modal/help/lls-help-python>
