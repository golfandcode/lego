"""
Hub Light Matrix submodule for LEGO SPIKE Prime.

Controls the 5x5 Light Matrix on the front of the Hub.

Usage::

    from hub import light_matrix

    light_matrix.write("Hello World")
"""

from typing import Awaitable, Iterable

# --- Image Constants ---

IMAGE_HEART: int
"""Built-in image: Heart (1)."""
IMAGE_HEART_SMALL: int
"""Built-in image: Small Heart (2)."""
IMAGE_HAPPY: int
"""Built-in image: Happy face (3)."""
IMAGE_SMILE: int
"""Built-in image: Smile (4)."""
IMAGE_SAD: int
"""Built-in image: Sad face (5)."""
IMAGE_CONFUSED: int
"""Built-in image: Confused face (6)."""
IMAGE_ANGRY: int
"""Built-in image: Angry face (7)."""
IMAGE_ASLEEP: int
"""Built-in image: Asleep face (8)."""
IMAGE_SURPRISED: int
"""Built-in image: Surprised face (9)."""
IMAGE_SILLY: int
"""Built-in image: Silly face (10)."""
IMAGE_FABULOUS: int
"""Built-in image: Fabulous face (11)."""
IMAGE_MEH: int
"""Built-in image: Meh face (12)."""
IMAGE_YES: int
"""Built-in image: Yes / checkmark (13)."""
IMAGE_NO: int
"""Built-in image: No / X (14)."""
IMAGE_CLOCK12: int
"""Built-in image: Clock at 12 (15)."""
IMAGE_CLOCK1: int
"""Built-in image: Clock at 1 (16)."""
IMAGE_CLOCK2: int
"""Built-in image: Clock at 2 (17)."""
IMAGE_CLOCK3: int
"""Built-in image: Clock at 3 (18)."""
IMAGE_CLOCK4: int
"""Built-in image: Clock at 4 (19)."""
IMAGE_CLOCK5: int
"""Built-in image: Clock at 5 (20)."""
IMAGE_CLOCK6: int
"""Built-in image: Clock at 6 (21)."""
IMAGE_CLOCK7: int
"""Built-in image: Clock at 7 (22)."""
IMAGE_CLOCK8: int
"""Built-in image: Clock at 8 (23)."""
IMAGE_CLOCK9: int
"""Built-in image: Clock at 9 (24)."""
IMAGE_CLOCK10: int
"""Built-in image: Clock at 10 (25)."""
IMAGE_CLOCK11: int
"""Built-in image: Clock at 11 (26)."""
IMAGE_ARROW_N: int
"""Built-in image: Arrow North (27)."""
IMAGE_ARROW_NE: int
"""Built-in image: Arrow North-East (28)."""
IMAGE_ARROW_E: int
"""Built-in image: Arrow East (29)."""
IMAGE_ARROW_SE: int
"""Built-in image: Arrow South-East (30)."""
IMAGE_ARROW_S: int
"""Built-in image: Arrow South (31)."""
IMAGE_ARROW_SW: int
"""Built-in image: Arrow South-West (32)."""
IMAGE_ARROW_W: int
"""Built-in image: Arrow West (33)."""
IMAGE_ARROW_NW: int
"""Built-in image: Arrow North-West (34)."""
IMAGE_GO_RIGHT: int
"""Built-in image: Go Right (35)."""
IMAGE_GO_LEFT: int
"""Built-in image: Go Left (36)."""
IMAGE_GO_UP: int
"""Built-in image: Go Up (37)."""
IMAGE_GO_DOWN: int
"""Built-in image: Go Down (38)."""
IMAGE_TRIANGLE: int
"""Built-in image: Triangle (39)."""
IMAGE_TRIANGLE_LEFT: int
"""Built-in image: Triangle Left (40)."""
IMAGE_CHESSBOARD: int
"""Built-in image: Chessboard (41)."""
IMAGE_DIAMOND: int
"""Built-in image: Diamond (42)."""
IMAGE_DIAMOND_SMALL: int
"""Built-in image: Small Diamond (43)."""
IMAGE_SQUARE: int
"""Built-in image: Square (44)."""
IMAGE_SQUARE_SMALL: int
"""Built-in image: Small Square (45)."""
IMAGE_RABBIT: int
"""Built-in image: Rabbit (46)."""
IMAGE_COW: int
"""Built-in image: Cow (47)."""
IMAGE_MUSIC_CROTCHET: int
"""Built-in image: Music Crotchet (48)."""
IMAGE_MUSIC_QUAVER: int
"""Built-in image: Music Quaver (49)."""
IMAGE_MUSIC_QUAVERS: int
"""Built-in image: Music Quavers (50)."""
IMAGE_PITCHFORK: int
"""Built-in image: Pitchfork (51)."""
IMAGE_XMAS: int
"""Built-in image: Christmas tree (52)."""
IMAGE_PACMAN: int
"""Built-in image: Pacman (53)."""
IMAGE_TARGET: int
"""Built-in image: Target (54)."""
IMAGE_TSHIRT: int
"""Built-in image: T-Shirt (55)."""
IMAGE_ROLLERSKATE: int
"""Built-in image: Rollerskate (56)."""
IMAGE_DUCK: int
"""Built-in image: Duck (57)."""
IMAGE_HOUSE: int
"""Built-in image: House (58)."""
IMAGE_TORTOISE: int
"""Built-in image: Tortoise (59)."""
IMAGE_BUTTERFLY: int
"""Built-in image: Butterfly (60)."""
IMAGE_STICKFIGURE: int
"""Built-in image: Stick Figure (61)."""
IMAGE_GHOST: int
"""Built-in image: Ghost (62)."""
IMAGE_SWORD: int
"""Built-in image: Sword (63)."""
IMAGE_GIRAFFE: int
"""Built-in image: Giraffe (64)."""
IMAGE_SKULL: int
"""Built-in image: Skull (65)."""
IMAGE_UMBRELLA: int
"""Built-in image: Umbrella (66)."""
IMAGE_SNAKE: int
"""Built-in image: Snake (67)."""


def clear() -> None:
    """Switches off all of the pixels on the Light Matrix.

    Example::

        from hub import light_matrix
        import time

        light_matrix.show_image(2)
        time.sleep_ms(2000)
        light_matrix.clear()
    """
    ...

def get_orientation() -> int:
    """Retrieve the current orientation of the Light Matrix.

    Can be used with the constants: ``orientation.UP``, ``orientation.LEFT``,
    ``orientation.RIGHT``, ``orientation.DOWN``.

    Returns:
        The current orientation.
    """
    ...

def get_pixel(x: int, y: int) -> int:
    """Retrieve the intensity of a specific pixel on the Light Matrix.

    Args:
        x: The X value (0 - 4).
        y: The Y value (0 - 4).

    Returns:
        The intensity of the pixel.

    Example::

        from hub import light_matrix

        light_matrix.show_image(1)
        print(light_matrix.get_pixel(2, 2))
    """
    ...

def set_orientation(top: int) -> int:
    """Change the orientation of the Light Matrix.

    All subsequent calls will use the new orientation. Can use constants:
    ``orientation.UP``, ``orientation.LEFT``, ``orientation.RIGHT``, ``orientation.DOWN``.

    Args:
        top: The side of the hub to be the top.

    Returns:
        The previous orientation.
    """
    ...

def set_pixel(x: int, y: int, intensity: int) -> None:
    """Sets the brightness of one pixel (one of the 25 LEDs) on the Light Matrix.

    Args:
        x: The X value (0 - 4).
        y: The Y value (0 - 4).
        intensity: How bright to light up the pixel (0-100).

    Example::

        from hub import light_matrix

        light_matrix.set_pixel(2, 2, 100)
    """
    ...

def show(pixels: Iterable[int]) -> None:
    """Change all the lights at the same time.

    Args:
        pixels: A list containing light intensity values for all 25 pixels.

    Example::

        from hub import light_matrix

        pixels = [100] * 25
        light_matrix.show(pixels)
    """
    ...

def show_image(image: int) -> None:
    """Display one of the built-in images on the display.

    Args:
        image: The id of the image to show (1-67). Use the IMAGE_* constants.

    Example::

        from hub import light_matrix

        light_matrix.show_image(light_matrix.IMAGE_HAPPY)
    """
    ...

def write(text: str, intensity: int = 100, time_per_character: int = 500) -> Awaitable:
    """Displays text on the Light Matrix, scrolling from right to left.

    Single characters are shown without scrolling.

    Args:
        text: The text to display.
        intensity: How bright to light up the pixels (0-100).
        time_per_character: How long to show each character in milliseconds.

    Example::

        from hub import light_matrix

        light_matrix.write("Hello, world!")
    """
    ...
