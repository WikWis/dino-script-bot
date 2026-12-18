import time
from collections.abc import Iterator

from browser import BrowserInterface, GameState
from game_logic import GameAction, GameLogicInterface


class GameRunner:
    def __init__(self, browser: BrowserInterface, logic: GameLogicInterface) -> None:
        self._browser = browser
        self._logic = logic

    def play_game(self) -> Iterator[GameState]:
        """Yield each observed state after applying the corresponding action."""
        previous_action = GameAction.RUN

        while (state := self._browser.get_game_state()) is not None:
            action = self._logic.decide(state)
            if action != previous_action:
                self._change_action(previous_action, action)
                previous_action = action

            yield state
            time.sleep(0.1 if state.crashed else 0.01)

    def _change_action(self, previous: GameAction, action: GameAction) -> None:
        if previous == GameAction.DUCK:
            self._browser.set_ducking(False)
        if action == GameAction.JUMP:
            self._browser.jump()
        elif action == GameAction.DUCK:
            self._browser.set_ducking(True)
