"""
Hub Motion Sensor submodule for LEGO SPIKE Prime.

Access the built-in motion sensor (accelerometer and gyroscope) on the Hub.

Usage::

    from hub import motion_sensor

    motion_sensor.up_face()
"""

# --- Gesture Constants ---

TAPPED: int
"""Gesture constant: tapped (0)."""
DOUBLE_TAPPED: int
"""Gesture constant: double tapped (1)."""
SHAKEN: int
"""Gesture constant: shaken (2)."""
FALLING: int
"""Gesture constant: falling (3)."""
UNKNOWN: int
"""Gesture constant: unknown (-1)."""

# --- Face Constants ---

TOP: int
"""The SPIKE Prime hub face with the Light Matrix (0)."""
FRONT: int
"""The SPIKE Prime hub face where the speaker is (1)."""
RIGHT: int
"""The right side of the SPIKE Prime hub when facing the front hub face (2)."""
BOTTOM: int
"""The side of the SPIKE Prime hub where the battery is (3)."""
BACK: int
"""The SPIKE Prime hub face with the USB charging port (4)."""
LEFT: int
"""The left side of the SPIKE Prime hub when facing the front hub face (5)."""


def acceleration(raw_unfiltered: bool = False) -> tuple[int, int, int]:
    """Returns a tuple containing x, y & z acceleration values as integers.

    The values are mili G, so 1/1000 G.

    Args:
        raw_unfiltered: If True, return raw and unfiltered data.

    Returns:
        A tuple of (x, y, z) acceleration in milli-G.
    """
    ...

def angular_velocity(raw_unfiltered: bool = False) -> tuple[int, int, int]:
    """Returns a tuple containing x, y & z angular velocity values as integers.

    The values are decidegrees per second.

    Args:
        raw_unfiltered: If True, return raw and unfiltered data.

    Returns:
        A tuple of (x, y, z) angular velocity in decidegrees per second.
    """
    ...

def gesture() -> int:
    """Returns the gesture recognized.

    Possible values are: ``TAPPED``, ``DOUBLE_TAPPED``, ``SHAKEN``,
    ``FALLING``, ``UNKNOWN``.

    Returns:
        The gesture constant.
    """
    ...

def get_yaw_face() -> int:
    """Retrieve the face of the hub that yaw is relative to.

    If you put the hub on a flat surface with the face returned pointing up,
    when you rotate the hub only the yaw will update.

    Returns:
        A face constant (``TOP``, ``FRONT``, ``RIGHT``, ``BOTTOM``, ``BACK``, ``LEFT``).
    """
    ...

def quaternion() -> tuple[float, float, float, float]:
    """Returns the hub orientation quaternion.

    Returns:
        A tuple of (w, x, y, z) quaternion values.
    """
    ...

def reset_tap_count() -> None:
    """Reset the tap count returned by the ``tap_count`` function."""
    ...

def reset_yaw(angle: int) -> None:
    """Change the yaw angle offset. The angle set will be the new yaw value.

    Args:
        angle: The new yaw angle offset.
    """
    ...

def set_yaw_face(up: int) -> bool:
    """Change what hub face is used as the yaw face.

    If you put the hub on a flat surface with this face pointing up,
    when you rotate the hub only the yaw will update.

    Args:
        up: The hub face to set as upwards (``TOP``, ``FRONT``, ``RIGHT``, ``BOTTOM``, ``BACK``, ``LEFT``).

    Returns:
        True if successful.
    """
    ...

def stable() -> bool:
    """Whether or not the hub is resting flat.

    Returns:
        True if the hub is stable/flat.
    """
    ...

def tap_count() -> int:
    """Returns the number of taps recognized since program start or last reset.

    Returns:
        The tap count.
    """
    ...

def tilt_angles() -> tuple[int, int, int]:
    """Returns a tuple containing yaw, pitch and roll values as integers.

    Values are decidegrees.

    Returns:
        A tuple of (yaw, pitch, roll) in decidegrees.
    """
    ...

def up_face() -> int:
    """Returns the Hub face that is currently facing up.

    Returns:
        A face constant (``TOP``, ``FRONT``, ``RIGHT``, ``BOTTOM``, ``BACK``, ``LEFT``).
    """
    ...
