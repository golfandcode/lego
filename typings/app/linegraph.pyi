"""
App Linegraph submodule for LEGO SPIKE Prime.

Used to make line graphs in the SPIKE App.

Usage::

    from app import linegraph
"""

from typing import Awaitable


def clear(color: int) -> None:
    """Clear data for a specific color from the line graph.

    Args:
        color: A color from the ``color`` module.
    """
    ...

def clear_all() -> None:
    """Clear all data from the line graph."""
    ...

def get_average(color: int) -> Awaitable:
    """Get the average value for a color on the line graph.

    Args:
        color: A color from the ``color`` module.
    """
    ...

def get_last(color: int) -> Awaitable:
    """Get the last plotted value for a color on the line graph.

    Args:
        color: A color from the ``color`` module.
    """
    ...

def get_max(color: int) -> Awaitable:
    """Get the maximum value for a color on the line graph.

    Args:
        color: A color from the ``color`` module.
    """
    ...

def get_min(color: int) -> Awaitable:
    """Get the minimum value for a color on the line graph.

    Args:
        color: A color from the ``color`` module.
    """
    ...

def hide() -> None:
    """Hide the line graph."""
    ...

def plot(color: int, x: float, y: float) -> None:
    """Plot a data point on the line graph.

    Args:
        color: A color from the ``color`` module.
        x: The X value.
        y: The Y value.
    """
    ...

def show(fullscreen: bool) -> None:
    """Show the line graph.

    Args:
        fullscreen: Show in full screen.
    """
    ...
