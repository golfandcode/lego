"""
App Sound submodule for LEGO SPIKE Prime.

Used to play sounds in the SPIKE App.

Usage::

    from app import sound
"""

from typing import Awaitable


def play(sound_name: str, volume: int = 100, pitch: int = 0, pan: int = 0) -> Awaitable:
    """Play a sound in the SPIKE App.

    Args:
        sound_name: The sound name as seen in the Word Blocks sound extension.
        volume: The volume (0-100).
        pitch: The pitch of the sound.
        pan: The pan effect (-100 = left speaker only, 0 = normal, 100 = right speaker only).
    """
    ...

def set_attributes(volume: int, pitch: int, pan: int) -> None:
    """Set the sound attributes.

    Args:
        volume: The volume (0-100).
        pitch: The pitch of the sound.
        pan: The pan effect (-100 = left speaker only, 0 = normal, 100 = right speaker only).
    """
    ...

def stop() -> None:
    """Stop all sounds playing in the app."""
    ...
