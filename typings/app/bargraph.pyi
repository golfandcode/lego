"""
App Bargraph submodule for LEGO SPIKE Prime.

Used to make bar graphs in the SPIKE App.

Usage::

    from app import bargraph
"""

from typing import Awaitable


def change(color: int, value: float) -> None:
    """Change a value on the bar graph.

    Args:
        color: A color from the ``color`` module.
        value: The value to change by.
    """
    ...

def clear_all() -> None:
    """Clear all values from the bar graph."""
    ...

def get_value(color: int) -> Awaitable:
    """Get the current value for a color on the bar graph.

    Args:
        color: A color from the ``color`` module.
    """
    ...

def hide() -> None:
    """Hide the bar graph."""
    ...

def set_value(color: int, value: float) -> None:
    """Set a value on the bar graph.

    Args:
        color: A color from the ``color`` module.
        value: The value to set.
    """
    ...

def show(fullscreen: bool) -> None:
    """Show the bar graph.

    Args:
        fullscreen: Show in full screen.
    """
    ...
