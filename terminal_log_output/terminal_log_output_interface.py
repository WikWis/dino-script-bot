from abc import ABC, abstractmethod


class TerminalLogOutputInterface(ABC):
    @abstractmethod
    def print(self, message: str) -> None:
        """Display a status message in the terminal."""
