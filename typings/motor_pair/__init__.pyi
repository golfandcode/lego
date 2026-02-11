"""
Motor Pair module for LEGO SPIKE Prime.

Used to run motors in a synchronized fashion. This mode is optimal for
creating drivebases where you'd want a pair of motors to start and stop
at the same time.

Usage::

    import motor_pair
    from hub import port

    motor_pair.pair(motor_pair.PAIR_1, port.A, port.B)
"""

from typing import Awaitable

# --- Constants ---

PAIR_1: int
"""First Motor Pair slot (0)."""
PAIR_2: int
"""Second Motor Pair slot (1)."""
PAIR_3: int
"""Third Motor Pair slot (2)."""


def pair(pair: int, left_motor: int, right_motor: int) -> None:
    """Pair two motors and store them in a pair slot.

    Use ``pair`` in all subsequent ``motor_pair`` related function calls.

    Args:
        pair: The pair slot (``PAIR_1``, ``PAIR_2``, or ``PAIR_3``).
        left_motor: The port of the left motor.
        right_motor: The port of the right motor.

    Example::

        import motor_pair
        from hub import port

        motor_pair.pair(motor_pair.PAIR_1, port.A, port.B)
    """
    ...

def unpair(pair: int) -> None:
    """Unpair a Motor Pair.

    Args:
        pair: The pair slot of the Motor Pair.
    """
    ...

def move(pair: int, steering: int, *, velocity: int = 360, acceleration: int = 1000) -> None:
    """Move a Motor Pair at a constant speed until a new command is given.

    Args:
        pair: The pair slot of the Motor Pair.
        steering: The steering (-100 to 100). 0 is straight, negative is left, positive is right.
        velocity: The velocity in degrees/sec.
        acceleration: The acceleration (deg/sec²) (1 - 10000).

    Example::

        import motor_pair
        from hub import port

        motor_pair.pair(motor_pair.PAIR_1, port.A, port.B)
        motor_pair.move(motor_pair.PAIR_1, 0)
    """
    ...

def move_for_degrees(pair: int, degrees: int, steering: int, *, velocity: int = 360, stop: int = 1, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Move a Motor Pair at a constant speed for a specific number of degrees.

    When awaited returns a status of the movement (``motor.READY``,
    ``motor.RUNNING``, ``motor.STALLED``, ``motor.CANCELED``,
    ``motor.ERROR``, ``motor.DISCONNECTED``).

    Args:
        pair: The pair slot of the Motor Pair.
        degrees: The number of degrees.
        steering: The steering (-100 to 100).
        velocity: The velocity in degrees/sec.
        stop: The behavior after stopping. Use ``motor`` module constants.
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).

    Example::

        import motor_pair
        from hub import port
        import runloop

        async def main():
            motor_pair.pair(motor_pair.PAIR_1, port.A, port.B)
            await motor_pair.move_for_degrees(motor_pair.PAIR_1, 360, 0, velocity=280)

        runloop.run(main())
    """
    ...

def move_for_time(pair: int, duration: int, steering: int, *, velocity: int = 360, stop: int = 1, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Move a Motor Pair at a constant speed for a specific duration.

    When awaited returns a status of the movement.

    Args:
        pair: The pair slot of the Motor Pair.
        duration: The duration in milliseconds.
        steering: The steering (-100 to 100).
        velocity: The velocity in degrees/sec.
        stop: The behavior after stopping. Use ``motor`` module constants.
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).
    """
    ...

def move_tank(pair: int, left_velocity: int, right_velocity: int, *, acceleration: int = 1000) -> None:
    """Perform a tank move on a Motor Pair at a constant speed until a new command is given.

    Args:
        pair: The pair slot of the Motor Pair.
        left_velocity: The velocity (deg/sec) of the left motor.
        right_velocity: The velocity (deg/sec) of the right motor.
        acceleration: The acceleration (deg/sec²) (1 - 10000).

    Example::

        import motor_pair
        from hub import port

        motor_pair.pair(motor_pair.PAIR_1, port.A, port.B)
        motor_pair.move_tank(motor_pair.PAIR_1, 1000, 1000)
    """
    ...

def move_tank_for_degrees(pair: int, degrees: int, left_velocity: int, right_velocity: int, *, stop: int = 1, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Perform a tank move on a Motor Pair for a specific number of degrees.

    When awaited returns a status of the movement.

    Args:
        pair: The pair slot of the Motor Pair.
        degrees: The number of degrees.
        left_velocity: The velocity (deg/sec) of the left motor.
        right_velocity: The velocity (deg/sec) of the right motor.
        stop: The behavior after stopping. Use ``motor`` module constants.
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).

    Example::

        import motor_pair
        from hub import port
        import runloop

        async def main():
            motor_pair.pair(motor_pair.PAIR_1, port.A, port.B)
            await motor_pair.move_tank_for_degrees(motor_pair.PAIR_1, 360, 1000, 1000)

        runloop.run(main())
    """
    ...

def move_tank_for_time(pair: int, left_velocity: int, right_velocity: int, duration: int, *, stop: int = 1, acceleration: int = 1000, deceleration: int = 1000) -> Awaitable:
    """Perform a tank move on a Motor Pair for a specific amount of time.

    When awaited returns a status of the movement.

    Args:
        pair: The pair slot of the Motor Pair.
        left_velocity: The velocity (deg/sec) of the left motor.
        right_velocity: The velocity (deg/sec) of the right motor.
        duration: The duration in milliseconds.
        stop: The behavior after stopping. Use ``motor`` module constants.
        acceleration: The acceleration (deg/sec²) (1 - 10000).
        deceleration: The deceleration (deg/sec²) (1 - 10000).
    """
    ...

def stop(pair: int, *, stop: int = 1) -> None:
    """Stop a Motor Pair.

    Args:
        pair: The pair slot of the Motor Pair.
        stop: The behavior after stopping. Use ``motor`` module constants (``COAST``, ``BRAKE``, ``HOLD``, etc.).

    Example::

        import motor_pair

        motor_pair.stop(motor_pair.PAIR_1)
    """
    ...
