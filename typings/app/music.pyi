"""
App Music submodule for LEGO SPIKE Prime.

Used to make music in the SPIKE App.

Usage::

    from app import music
"""

# --- Drum Constants ---

DRUM_BASS: int
"""Drum constant: Bass (2)."""
DRUM_BONGO: int
"""Drum constant: Bongo (13)."""
DRUM_CABASA: int
"""Drum constant: Cabasa (15)."""
DRUM_CLAVES: int
"""Drum constant: Claves (9)."""
DRUM_CLOSED_HI_HAT: int
"""Drum constant: Closed Hi-Hat (6)."""
DRUM_CONGA: int
"""Drum constant: Conga (14)."""
DRUM_COWBELL: int
"""Drum constant: Cowbell (11)."""
DRUM_CRASH_CYMBAL: int
"""Drum constant: Crash Cymbal (4)."""
DRUM_CUICA: int
"""Drum constant: Cuica (18)."""
DRUM_GUIRO: int
"""Drum constant: Guiro (16)."""
DRUM_HAND_CLAP: int
"""Drum constant: Hand Clap (8)."""
DRUM_OPEN_HI_HAT: int
"""Drum constant: Open Hi-Hat (5)."""
DRUM_SIDE_STICK: int
"""Drum constant: Side Stick (3)."""
DRUM_SNARE: int
"""Drum constant: Snare (1)."""
DRUM_TAMBOURINE: int
"""Drum constant: Tambourine (7)."""
DRUM_TRIANGLE: int
"""Drum constant: Triangle (12)."""
DRUM_VIBRASLAP: int
"""Drum constant: Vibraslap (17)."""
DRUM_WOOD_BLOCK: int
"""Drum constant: Wood Block (10)."""

# --- Instrument Constants ---

INSTRUMENT_BASS: int
"""Instrument constant: Bass (6)."""
INSTRUMENT_BASSOON: int
"""Instrument constant: Bassoon (14)."""
INSTRUMENT_CELLO: int
"""Instrument constant: Cello (8)."""
INSTRUMENT_CHOIR: int
"""Instrument constant: Choir (15)."""
INSTRUMENT_CLARINET: int
"""Instrument constant: Clarinet (10)."""
INSTRUMENT_ELECTRIC_GUITAR: int
"""Instrument constant: Electric Guitar (5)."""
INSTRUMENT_ELECTRIC_PIANO: int
"""Instrument constant: Electric Piano (2)."""
INSTRUMENT_FLUTE: int
"""Instrument constant: Flute (12)."""
INSTRUMENT_GUITAR: int
"""Instrument constant: Guitar (4)."""
INSTRUMENT_MARIMBA: int
"""Instrument constant: Marimba (19)."""
INSTRUMENT_MUSIC_BOX: int
"""Instrument constant: Music Box (17)."""
INSTRUMENT_ORGAN: int
"""Instrument constant: Organ (3)."""
INSTRUMENT_PIANO: int
"""Instrument constant: Piano (1)."""
INSTRUMENT_PIZZICATO: int
"""Instrument constant: Pizzicato (7)."""
INSTRUMENT_SAXOPHONE: int
"""Instrument constant: Saxophone (11)."""
INSTRUMENT_STEEL_DRUM: int
"""Instrument constant: Steel Drum (18)."""
INSTRUMENT_SYNTH_LEAD: int
"""Instrument constant: Synth Lead (20)."""
INSTRUMENT_SYNTH_PAD: int
"""Instrument constant: Synth Pad (21)."""
INSTRUMENT_TROMBONE: int
"""Instrument constant: Trombone (9)."""
INSTRUMENT_VIBRAPHONE: int
"""Instrument constant: Vibraphone (16)."""
INSTRUMENT_WOODEN_FLUTE: int
"""Instrument constant: Wooden Flute (13)."""


def play_drum(drum: int) -> None:
    """Play a drum sound.

    Args:
        drum: The drum name constant (e.g., ``DRUM_SNARE``, ``DRUM_BASS``).
    """
    ...

def play_instrument(instrument: int, note: int, duration: int) -> None:
    """Play an instrument sound.

    Args:
        instrument: The instrument name constant (e.g., ``INSTRUMENT_PIANO``).
        note: The MIDI note to play (0-130).
        duration: The duration in milliseconds.
    """
    ...
