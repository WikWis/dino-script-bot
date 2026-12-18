from abc import ABC, abstractmethod


class ConfigProviderInterface(ABC):
    @abstractmethod
    def get_game_url(self) -> str:
        """Return the configured game URL."""
