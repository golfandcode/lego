"""
Color Sensor module for LEGO SPIKE Prime.

Enables you to write code that reacts to specific colors or the intensity
of the reflected light.

The Color Sensor can recognize: Red, Green, Blue, Magenta, Yellow, Orange,
Azure, Black, White.

Usage::

    import color_sensor
    from hub import port

    color_sensor.reflection(port.A)
"""


def color(port: int) -> int:
    """Returns the color value of the detected color.

    Use the ``color`` module to map the color value to a specific color.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        An integer representing the detected color. Compare with ``color`` module constants.

    Example::

        import color_sensor
        from hub import port
        import color

        if color_sensor.color(port.A) is color.RED:
            print("Red detected")
    """
    ...

def reflection(port: int) -> int:
    """Retrieves the intensity of the reflected light (0-100%).

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The reflected light intensity as an integer (0-100).
    """
    ...

def rgbi(port: int) -> tuple[int, int, int, int]:
    """Retrieves the overall color intensity and intensity of red, green and blue.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        A tuple of (red, green, blue, intensity).
    """
    ...
