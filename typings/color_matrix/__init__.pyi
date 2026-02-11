"""
Color Matrix module for LEGO SPIKE Prime.

Controls the 3x3 Color Matrix light accessory.

Usage::

    import color_matrix
    from hub import port

    color_matrix.set_pixel(port.A, 1, 1, (color.BLUE, 10))
"""


def clear(port: int) -> None:
    """Turn off all pixels on a Color Matrix.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Example::

        from hub import port
        import color_matrix

        color_matrix.clear(port.A)
    """
    ...

def get_pixel(port: int, x: int, y: int) -> tuple[int, int]:
    """Retrieve a specific pixel represented as a tuple containing the color and intensity.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        x: The X value (0 - 2).
        y: The Y value (0 - 2).

    Returns:
        A tuple of (color, intensity).

    Example::

        from hub import port
        import color_matrix

        print(color_matrix.get_pixel(port.A, 0, 0))
    """
    ...

def set_pixel(port: int, x: int, y: int, pixel: tuple[int, int]) -> None:
    """Change a single pixel on a Color Matrix.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        x: The X value (0 - 2).
        y: The Y value (0 - 2).
        pixel: Tuple of (color, intensity). Color from ``color`` module, intensity is brightness.

    Example::

        from hub import port
        import color
        import color_matrix

        color_matrix.set_pixel(port.A, 0, 0, (color.RED, 10))
    """
    ...

def show(port: int, pixels: list[tuple[int, int]]) -> None:
    """Change all pixels at once on a Color Matrix.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        pixels: A list containing color and intensity value tuples for all 9 pixels.

    Example::

        from hub import port
        import color
        import color_matrix

        pixels = [(color.BLUE, 10)] * 9
        color_matrix.show(port.A, pixels)
    """
    ...
