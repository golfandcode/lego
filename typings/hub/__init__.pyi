"""
Hub module for LEGO SPIKE Prime.

Contains submodules for controlling the Hub's built-in components:
button, light, light_matrix, motion_sensor, port, and sound.

Usage::

    from hub import port, light_matrix, button, light, motion_sensor, sound
"""

from . import button as button
from . import light as light
from . import light_matrix as light_matrix
from . import motion_sensor as motion_sensor
from . import port as port
from . import sound as sound


def device_uuid() -> str:
    """Retrieve the device id.

    Returns:
        The device UUID as a string.
    """
    ...

def hardware_id() -> str:
    """Retrieve the hardware id.

    Returns:
        The hardware ID as a string.
    """
    ...

def power_off() -> int:
    """Turns off the hub.

    Returns:
        An integer status.
    """
    ...

def temperature() -> int:
    """Retrieve the hub temperature.

    Measured in decidegrees celsius (d°C) which is 1/10 of a degree celsius (°C).

    Returns:
        The temperature in decidegrees celsius.
    """
    ...
