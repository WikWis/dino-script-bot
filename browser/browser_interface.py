from abc import ABC, abstractmethod

from .game_state import GameState


class BrowserInterface(ABC):
    @abstractmethod
    def open_game(self, url: str) -> None:
        """Open the game and wait until it is ready."""

    @abstractmethod
    def start_game(self) -> None:
        """Start the game in the controlled tab."""

    @abstractmethod
    def jump(self) -> None:
        """Send a single jump command."""

    @abstractmethod
    def set_ducking(self, enabled: bool) -> None:
        """Hold or release the down arrow in the game."""

    @abstractmethod
    def get_game_state(self) -> GameState | None:
        """Read one frame, or return None if the browser was closed."""

    @abstractmethod
    def close(self) -> None:
        """Close the browser session."""
