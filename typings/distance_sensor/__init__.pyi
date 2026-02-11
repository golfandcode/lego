"""
Distance Sensor module for LEGO SPIKE Prime.

Enables you to write code that reacts to specific distances or light up
the Distance Sensor in different ways.

Usage::

    import distance_sensor
    from hub import port

    distance_sensor.distance(port.A)
"""


def clear(port: int) -> None:
    """Turns off all the lights in the Distance Sensor connected to ``port``.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
    """
    ...

def distance(port: int) -> int:
    """Retrieve the distance in millimeters captured by the Distance Sensor.

    If the Distance Sensor cannot read a valid distance it will return -1.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The distance in millimeters, or -1 if no valid distance.
    """
    ...

def get_pixel(port: int, x: int, y: int) -> int:
    """Retrieve the intensity of a specific light on the Distance Sensor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        x: The X value (0 - 3).
        y: The Y value (0 - 3).

    Returns:
        The intensity of the pixel.
    """
    ...

def set_pixel(port: int, x: int, y: int, intensity: int) -> None:
    """Changes the intensity of a specific light on the Distance Sensor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        x: The X value (0 - 3).
        y: The Y value (0 - 3).
        intensity: How bright to light up the pixel.
    """
    ...

def show(port: int, pixels: list[int]) -> None:
    """Change all the lights at the same time.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        pixels: A list containing intensity values for all 4 pixels.

    Example::

        from hub import port
        import distance_sensor

        pixels = [100] * 4
        distance_sensor.show(port.A, pixels)
    """
    ...
