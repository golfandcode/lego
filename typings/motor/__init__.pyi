"""
Motor module for LEGO SPIKE Prime.

Controls individual motors connected to the Hub ports.

Usage::

    import motor
    from hub import port

    motor.run(port.A, 1000)

Velocity ranges depend on motor type:

- Small motor (essential): -660 to 660
- Medium motor: -1110 to 1110
- Large motor: -1050 to 1050
"""

from typing import Awaitable

# --- Constants ---

READY: int
"""Motor status: ready (0)."""
RUNNING: int
"""Motor status: running (1)."""
STALLED: int
"""Motor status: stalled (2)."""
CANCELLED: int
"""Motor status: cancelled (3)."""
ERROR: int
"""Motor status: error (4)."""
DISCONNECTED: int
"""Motor status: disconnected (5)."""

COAST: int
"""Stop behavior: coast until a stop (0)."""
BRAKE: int
"""Stop behavior: brake and continue to brake after stop (1)."""
HOLD: int
"""Stop behavior: hold position (2)."""
CONTINUE: int
"""Stop behavior: keep running at current velocity (3)."""
SMART_COAST: int
"""Stop behavior: brake until stop, then coast and compensate for inaccuracies (4)."""
SMART_BRAKE: int
"""Stop behavior: brake and continue to brake, compensate for inaccuracies (5)."""

CLOCKWISE: int
"""Direction constant: clockwise (0)."""
COUNTERCLOCKWISE: int
"""Direction constant: counterclockwise (1)."""
SHORTEST_PATH: int
"""Direction constant: shortest path (2)."""
LONGEST_PATH: int
"""Direction constant: longest path (3)."""


def absolute_position(port: int) -> int:
    """Get the absolute position of a Motor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The absolute position in degrees.
    """
    ...

def get_duty_cycle(port: int) -> int:
    """Get the PWM of a Motor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The current duty cycle.
    """
    ...

def relative_position(port: int) -> int:
    """Get the relative position of a Motor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The relative position in degrees.
    """
    ...

def reset_relative_position(port: int, position: int) -> None:
    """Change the position used as the offset when using ``run_to_relative_position``.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        position: The degree of the motor.
    """
    ...

def run(port: int, velocity: int, *, acceleration: int = 1000) -> None:
    """Start a Motor at a constant speed.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        velocity: The velocity in degrees/sec.
        acceleration: The acceleration (deg/sec²) (1 - 10000).

    Example::

        from hub import port
        import motor

        motor.run(port.A, 1000)
    """
    ...

def run_for_degrees(port: int, degrees: int, velocity: int, *, stop: int = BRAKE, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Turn a motor for a specific number of degrees.

    When awaited returns a status of the movement (``READY``, ``RUNNING``,
    ``STALLED``, ``CANCELED``, ``ERROR``, ``DISCONNECTED``).

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        degrees: The number of degrees.
        velocity: The velocity in degrees/sec.
        stop: The behavior after stopping. Use motor constants (``COAST``, ``BRAKE``, ``HOLD``, etc.).
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).

    Example::

        import motor
        from hub import port

        await motor.run_for_degrees(port.A, 360, 720)
    """
    ...

def run_for_time(port: int, duration: int, velocity: int, *, stop: int = BRAKE, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Run a Motor for a limited amount of time.

    When awaited returns a status of the movement (``READY``, ``RUNNING``,
    ``STALLED``, ``ERROR``, ``DISCONNECTED``).

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        duration: The duration in milliseconds.
        velocity: The velocity in degrees/sec.
        stop: The behavior after stopping. Use motor constants.
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).

    Example::

        import motor
        from hub import port
        import runloop

        async def main():
            await motor.run_for_time(port.A, 1000, 1000)

        runloop.run(main())
    """
    ...

def run_to_absolute_position(port: int, position: int, velocity: int, *, direction: int = SHORTEST_PATH, stop: int = BRAKE, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Turn a motor to an absolute position.

    When awaited returns a status of the movement (``READY``, ``RUNNING``,
    ``STALLED``, ``CANCELED``, ``ERROR``, ``DISCONNECTED``).

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        position: The degree of the motor.
        velocity: The velocity in degrees/sec.
        direction: The direction to turn (``CLOCKWISE``, ``COUNTERCLOCKWISE``, ``SHORTEST_PATH``, ``LONGEST_PATH``).
        stop: The behavior after stopping. Use motor constants.
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).
    """
    ...

def run_to_relative_position(port: int, position: int, velocity: int, *, stop: int = BRAKE, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Turn a motor to a position relative to the current position.

    When awaited returns a status of the movement (``READY``, ``RUNNING``,
    ``STALLED``, ``CANCELED``, ``ERROR``, ``DISCONNECTED``).

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        position: The degree of the motor.
        velocity: The velocity in degrees/sec.
        stop: The behavior after stopping. Use motor constants.
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).
    """
    ...

def set_duty_cycle(port: int, pwm: int) -> None:
    """Start a Motor with a specific PWM.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        pwm: The PWM value (-10000 to 10000).
    """
    ...

def stop(port: int, *, stop: int = BRAKE) -> None:
    """Stop a motor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        stop: The behavior after stopping. Use motor constants (``COAST``, ``BRAKE``, ``HOLD``, etc.).

    Example::

        from hub import port
        import motor, time

        motor.run(port.A, 1000)
        time.sleep_ms(2000)
        motor.stop(port.A)
    """
    ...

def velocity(port: int) -> int:
    """Get the velocity (deg/sec) of a Motor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The current velocity in degrees per second.
    """
    ...
