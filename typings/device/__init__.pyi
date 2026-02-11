"""
Device module for LEGO SPIKE Prime.

Enables you to write code to get information about devices plugged into the hub.

Usage::

    import device
    from hub import port

    device.id(port.A)
"""


def data(port: int) -> tuple[int, ...]:
    """Retrieve the raw LPF-2 data from a device.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        A tuple of raw data values.
    """
    ...

def id(port: int) -> int:
    """Retrieve the device id of a device. Each device has an id based on its type.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The device id.
    """
    ...

def get_duty_cycle(port: int) -> int:
    """Retrieve the duty cycle for a device. Returned values are in range 0 to 10000.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        The duty cycle (0-10000).
    """
    ...

def ready(port: int) -> bool:
    """Test for readiness of an attached device.

    When a device is attached to the hub it might take a short amount of time
    before it's ready to accept requests.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.

    Returns:
        True if the device is ready.
    """
    ...

def set_duty_cycle(port: int, duty_cycle: int) -> None:
    """Set the duty cycle on a device. Range 0 to 10000.

    Args:
        port: A port from the ``port`` submodule in the ``hub`` module.
        duty_cycle: The PWM value (0-10000).
    """
    ...
