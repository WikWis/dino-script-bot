from contextlib import closing

from selenium.common.exceptions import InvalidSessionIdException, NoSuchWindowException

from browser import SeleniumBrowser
from env_provider import EnvConfigProvider
from game_logic import RuleBasedGameLogic
from game_runner import GameRunner


def main() -> None:
    if __name__ != "__main__":
        return

    game_url = EnvConfigProvider().get_game_url()
    with closing(SeleniumBrowser()) as browser:
        try:
            browser.open_game(game_url)
            browser.start_game()
            runner = GameRunner(browser, RuleBasedGameLogic())
            runner.play_game()
        except (KeyboardInterrupt, InvalidSessionIdException, NoSuchWindowException):
            pass
        print()


main()
