"""
App Display submodule for LEGO SPIKE Prime.

Used to show images in the SPIKE App.

Usage::

    from app import display
"""

# --- Constants ---

IMAGE_ROBOT_1: int
"""Display image constant (1)."""
IMAGE_ROBOT_2: int
"""Display image constant (2)."""
IMAGE_ROBOT_3: int
"""Display image constant (3)."""
IMAGE_ROBOT_4: int
"""Display image constant (4)."""
IMAGE_ROBOT_5: int
"""Display image constant (5)."""
IMAGE_HUB_1: int
"""Display image constant (6)."""
IMAGE_HUB_2: int
"""Display image constant (7)."""
IMAGE_HUB_3: int
"""Display image constant (8)."""
IMAGE_HUB_4: int
"""Display image constant (9)."""
IMAGE_AMUSEMENT_PARK: int
"""Display image constant (10)."""
IMAGE_BEACH: int
"""Display image constant (11)."""
IMAGE_HAUNTED_HOUSE: int
"""Display image constant (12)."""
IMAGE_CARNIVAL: int
"""Display image constant (13)."""
IMAGE_BOOKSHELF: int
"""Display image constant (14)."""
IMAGE_PLAYGROUND: int
"""Display image constant (15)."""
IMAGE_MOON: int
"""Display image constant (16)."""
IMAGE_CAVE: int
"""Display image constant (17)."""
IMAGE_OCEAN: int
"""Display image constant (18)."""
IMAGE_POLAR_BEAR: int
"""Display image constant (19)."""
IMAGE_PARK: int
"""Display image constant (20)."""
IMAGE_RANDOM: int
"""Display image constant: shows a random image (21)."""


def hide() -> None:
    """Hide the display."""
    ...

def image(image: int) -> None:
    """Show an image on the display.

    Args:
        image: The id of the image to show (1-21). Use the IMAGE_* constants.
    """
    ...

def show(fullscreen: bool) -> None:
    """Show the display.

    Args:
        fullscreen: Show in full screen.
    """
    ...

def text(text: str) -> None:
    """Display text on the app display.

    Args:
        text: The text to display.
    """
    ...
