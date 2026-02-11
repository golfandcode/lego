"""
Color module for LEGO SPIKE Prime.

Contains all the color constants to use with the ``color_matrix``,
``color_sensor`` and ``light`` modules.

Usage::

    import color

    if color_sensor.color(port.A) is color.RED:
        print("Red detected")
"""

BLACK: int
"""Color constant for black (0). Turns off lights when used with the ``light`` module."""
MAGENTA: int
"""Color constant for magenta (1)."""
PURPLE: int
"""Color constant for purple (2)."""
BLUE: int
"""Color constant for blue (3)."""
AZURE: int
"""Color constant for azure (4)."""
TURQUOISE: int
"""Color constant for turquoise (5)."""
GREEN: int
"""Color constant for green (6)."""
YELLOW: int
"""Color constant for yellow (7)."""
ORANGE: int
"""Color constant for orange (8)."""
RED: int
"""Color constant for red (9)."""
WHITE: int
"""Color constant for white (10)."""
UNKNOWN: int
"""Color constant for unknown color (-1)."""
