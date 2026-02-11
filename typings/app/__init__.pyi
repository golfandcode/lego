"""
App module for LEGO SPIKE Prime.

Used to communicate between the hub and the SPIKE App.

Contains submodules: bargraph, display, linegraph, music, sound.

Usage::

    from app import bargraph, display, linegraph, music, sound
"""

from . import bargraph as bargraph
from . import display as display
from . import linegraph as linegraph
from . import music as music
from . import sound as sound
