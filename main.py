import time
from contextlib import closing

from browser import BrowserInterface, SeleniumBrowser
from env_provider import EnvConfigProvider


def monitor_game(browser: BrowserInterface) -> None:

    previous_line = ""

    while (state := browser.get_game_state()) is not None:

        obstacles = ", ".join(
            f"{item.type} (x={item.x}, y={item.y}, odstęp={item.distance} px)"
            for item in state.obstacles
        )

        status = " | Koniec gry" if state.crashed else ""

        line = f"Wynik: {state.score} | Przeszkody: {obstacles or 'brak'}{status}"

        if line != previous_line:
            print("\r" + line.ljust(len(previous_line)), end="", flush=True)
            previous_line = line

        time.sleep(0.1)


def main() -> None:
    if __name__ != "__main__":
        return

    game_url = EnvConfigProvider().get_game_url()
    with closing(SeleniumBrowser()) as browser:
        browser.open_game(game_url)
        browser.start_game()
        try:
            monitor_game(browser)
        except KeyboardInterrupt:
            pass
        print()


main()
