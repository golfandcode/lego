"""
Hub Light submodule for LEGO SPIKE Prime.

Change the color of the lights on the SPIKE Prime hub.

Usage::

    from hub import light
    import color

    light.color(light.POWER, color.RED)
"""

POWER: int
"""The power button light. On SPIKE Prime it's the button between the left and right buttons (0)."""
CONNECT: int
"""The light around the Bluetooth connect button on SPIKE Prime (1)."""


def color(light: int, color: int) -> None:
    """Change the color of a light on the hub.

    Args:
        light: The light on the hub (``POWER`` or ``CONNECT``).
        color: A color from the ``color`` module.

    Example::

        from hub import light
        import color

        light.color(light.POWER, color.RED)
    """
    ...
