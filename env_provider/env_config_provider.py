from pathlib import Path

from dotenv import dotenv_values

from .config_provider_interface import ConfigProviderInterface


class EnvConfigProvider(ConfigProviderInterface):
    def __init__(self, env_file: Path = Path(__file__).parent.parent / ".env") -> None:
        self._env_file = env_file

    def get_game_url(self) -> str:
        if not self._env_file.is_file():
            raise SystemExit("Skopiuj .env.example do .env i ustaw GAME_URL.")

        config = dotenv_values(self._env_file)
        url = (config.get("GAME_URL") or "").strip()
        if not url:
            raise SystemExit("Ustaw GAME_URL w pliku .env.")
        return url
