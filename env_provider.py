from abc import ABC, abstractmethod
from pathlib import Path

from dotenv import dotenv_values


class ConfigProviderInterface(ABC):
    @abstractmethod
    def get_game_url(self) -> str:
        """Return the configured game URL."""


class EnvConfigProvider(ConfigProviderInterface):
    def __init__(self, env_file: Path = Path(__file__).with_name(".env")) -> None:
        self._env_file = env_file

    def get_game_url(self) -> str:
        if not self._env_file.is_file():
            raise SystemExit("Skopiuj .env.example do .env i ustaw GAME_URL.")

        config = dotenv_values(self._env_file)
        url = (config.get("GAME_URL") or "").strip()
        if not url:
            raise SystemExit("Ustaw GAME_URL w pliku .env.")
        return url
