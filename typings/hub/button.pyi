"""
Hub Button submodule for LEGO SPIKE Prime.

React to buttons being pressed on the hub.

Usage::

    from hub import button

    button.pressed(button.LEFT)
"""

LEFT: int
"""Left button next to the power button on the SPIKE Prime hub (1)."""
RIGHT: int
"""Right button next to the power button on the SPIKE Prime hub (2)."""


def pressed(button: int) -> int:
    """Check if a button is pressed and for how long.

    Returns 0 if the button is not pressed, or the duration in milliseconds
    that the button has been pressed.

    Args:
        button: A button constant (``LEFT`` or ``RIGHT``).

    Returns:
        The duration the button has been pressed in milliseconds, or 0 if not pressed.

    Example::

        from hub import button

        left_button_press_duration = 0

        while not button.pressed(button.LEFT):
            pass

        while button.pressed(button.LEFT):
            left_button_press_duration = button.pressed(button.LEFT)

        print("Left button was pressed for " + str(left_button_press_duration) + " milliseconds")
    """
    ...
