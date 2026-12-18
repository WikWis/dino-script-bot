from shutil import get_terminal_size

from .terminal_log_output_interface import TerminalLogOutputInterface


class FixedWidthTerminalLogOutput(TerminalLogOutputInterface):
    def __init__(self, width: int = 100) -> None:
        if width < 1:
            raise ValueError("Width must be positive.")
        self._width = width
        self._previous_line = ""

    def print(self, message: str) -> None:
        # Leave the last column free to prevent automatic line wrapping.
        width = min(self._width, max(1, get_terminal_size().columns - 1))
        line = " ".join(message.splitlines()).expandtabs()
        if len(line) > width:
            line = line[:width - 1] + "…"

        line = line.ljust(width)
        if line != self._previous_line:
            print("\r" + line, end="", flush=True)
            self._previous_line = line
