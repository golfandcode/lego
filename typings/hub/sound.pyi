"""
Hub Sound submodule for LEGO SPIKE Prime.

Play sounds from the hub speaker.

Usage::

    from hub import sound

    sound.beep(440, 500, 100)
"""

from typing import Awaitable

# --- Constants ---

ANY: int
"""Channel constant: any available channel (-2)."""
DEFAULT: int
"""Channel constant: default channel (-1)."""
WAVEFORM_SINE: int
"""Waveform constant: sine wave (1)."""
WAVEFORM_SAWTOOTH: int
"""Waveform constant: sawtooth wave (3)."""
WAVEFORM_SQUARE: int
"""Waveform constant: square wave (2)."""
WAVEFORM_TRIANGLE: int
"""Waveform constant: triangle wave (1)."""


def beep(freq: int = 440, duration: int = 500, volume: int = 100, *, attack: int = 0, decay: int = 0, sustain: int = 100, release: int = 0, transition: int = 10, waveform: int = 1, channel: int = -1) -> Awaitable:
    """Plays a beep sound from the hub.

    Args:
        freq: The frequency to play in Hz.
        duration: The duration in milliseconds.
        volume: The volume (0-100).
        attack: Time for initial run-up of level from nil to peak (ms).
        decay: Time for run-down from attack level to sustain level (ms).
        sustain: Level during the main sequence of the sound's duration.
        release: Time for level to decay from sustain to zero after release (ms).
        transition: Time in milliseconds to transition into the sound if something is already playing.
        waveform: The synthesized waveform (``WAVEFORM_SINE``, ``WAVEFORM_SQUARE``, ``WAVEFORM_SAWTOOTH``, ``WAVEFORM_TRIANGLE``).
        channel: The desired channel (``DEFAULT`` or ``ANY``).

    Example::

        from hub import sound

        sound.beep(440, 500, 100)
    """
    ...

def stop() -> None:
    """Stops all noise from the hub."""
    ...

def volume(volume: int) -> None:
    """Set the hub speaker volume.

    Args:
        volume: The volume (0-100).
    """
    ...
