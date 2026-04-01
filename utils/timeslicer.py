from time import ticks_ms


class TimeSlicer:
    """Executes a function at fixed time intervals."""

    def __init__(self, function, wait: int) -> None:
        """Initialize with a function and interval in milliseconds."""
        self.function = function
        self.function_name = function.__name__
        self.wait = wait
        self.stamp = ticks_ms()

    def update(self):
        """Check elapsed time and execute function if interval has passed."""
        elapsed = ticks_ms() - self.stamp
        if elapsed >= self.wait:
            if elapsed >= self.wait * 2:
                print(f"Warning: TimeSlicer '{self.function_name}' is lagging behind schedule!")
            self.stamp = ticks_ms()
            self.function()
