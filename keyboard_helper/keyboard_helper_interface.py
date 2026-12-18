from abc import ABC, abstractmethod


class KeyboardHelperInterface(ABC):
    @abstractmethod
    def press(self, key: str) -> None:
        """Press and release a key once."""

    @abstractmethod
    def key_down(self, key: str) -> None:
        """Keep a key pressed until key_up is called."""

    @abstractmethod
    def key_up(self, key: str) -> None:
        """Release a pressed key."""

    @abstractmethod
    def hold(self, key: str, duration: float) -> None:
        """Hold a key for the given number of seconds, then release it."""
