"""
Force Sensor module for LEGO SPIKE Prime.

Contains all functions and constants to use the Force Sensor.

Usage::

    import force_sensor
    from hub import port

    force_sensor.force(port.A)
"""


def force(port: int) -> int:
    """Retrieves the measured force as decinewton. Values range from 0 to 100.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The force in decinewtons (0-100). Maximum is 10 newtons = 100 dN.

    Example::

        from hub import port
        import force_sensor

        print(force_sensor.force(port.A))
    """
    ...

def pressed(port: int) -> bool:
    """Tests whether the button on the sensor is pressed.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        True if the force sensor connected to port is pressed.

    Example::

        from hub import port
        import force_sensor

        print(force_sensor.pressed(port.A))
    """
    ...

def raw(port: int) -> int:
    """Returns the raw, uncalibrated force value of the force sensor.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The raw force value.

    Example::

        from hub import port
        import force_sensor

        print(force_sensor.raw(port.A))
    """
    ...
