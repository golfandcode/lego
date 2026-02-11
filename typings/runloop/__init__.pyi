"""
Runloop module for LEGO SPIKE Prime.

Controls the run loop on the Hub and lets you run asynchronous functions.

Usage::

    import runloop

    async def main():
        # Write your program here.

    runloop.run(main())
"""

from typing import Awaitable, Callable


def run(*functions: Awaitable) -> None:
    """Start any number of parallel async functions.

    This is the function you should use to create programs with a similar
    structure to Word Blocks. You can pass multiple coroutines as
    comma-separated arguments to run them concurrently.

    Args:
        *functions: The async functions (coroutines) to run.

    Example::

        import runloop

        async def main():
            print("Hello!")

        runloop.run(main())
    """
    ...

def sleep_ms(duration: int) -> Awaitable:
    """Pause the execution of the application for any amount of milliseconds.

    Unlike ``time.sleep_ms()``, this pauses only the current coroutine in a
    non-blocking way, allowing other coroutines to continue running.

    Args:
        duration: The duration in milliseconds.

    Example::

        from hub import light_matrix
        import runloop

        async def main():
            light_matrix.write("Hi!")
            await runloop.sleep_ms(10000)
            light_matrix.write("Are you still here?")

        runloop.run(main())
    """
    ...

def until(function: Callable[[], bool], timeout: int = 0) -> Awaitable:
    """Returns an awaitable that resolves when the callable returns ``True`` or when it times out.

    Args:
        function: A callable with no parameters that returns either ``True`` or ``False``.
        timeout: A timeout in milliseconds. 0 means no timeout.

    Example::

        import color_sensor
        import color
        from hub import port
        import runloop

        def is_color_red():
            return color_sensor.color(port.A) is color.RED

        async def main():
            await runloop.until(is_color_red)
            print("Red!")

        runloop.run(main())
    """
    ...
