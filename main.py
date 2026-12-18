import time
import webbrowser

from env_provider import EnvConfigProvider
from keyboard_helper import PyAutoGuiKeyboardHelper


def main():
    if __name__ != "__main__":
        return

    game_url = EnvConfigProvider().get_game_url()
    keyboard = PyAutoGuiKeyboardHelper()

    if not webbrowser.open_new_tab(game_url):
        raise SystemExit(f"Nie udało się otworzyć przeglądarki. Otwórz {game_url}")

    time.sleep(3)
    keyboard.press("space")


main()
