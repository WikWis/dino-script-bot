import time

from browser import BrowserInterface, GameState
from game_logic import GameAction, GameLogicInterface


class GameRunner:
    def __init__(self, browser: BrowserInterface, logic: GameLogicInterface) -> None:
        self._browser = browser
        self._logic = logic

    def play_game(self) -> None:
        previous_action = GameAction.RUN
        previous_line = ""

        while (state := self._browser.get_game_state()) is not None:
            action = self._logic.decide(state)
            if action != previous_action:
                self._change_action(previous_action, action)
                previous_action = action

            line = self._format_status(state)
            if line != previous_line:
                print("\r" + line.ljust(len(previous_line)), end="", flush=True)
                previous_line = line

            time.sleep(0.1 if state.crashed else 0.01)

    def _change_action(self, previous: GameAction, action: GameAction) -> None:
        if previous == GameAction.DUCK:
            self._browser.set_ducking(False)
        if action == GameAction.JUMP:
            self._browser.jump()
        elif action == GameAction.DUCK:
            self._browser.set_ducking(True)

    @staticmethod
    def _format_status(state: GameState) -> str:
        obstacles = ", ".join(
            f"{item.type} (x={item.x}, y={item.y}, odstęp={item.distance} px)"
            for item in state.obstacles
        )
        status = " | Koniec gry" if state.crashed else ""
        return f"Wynik: {state.score} | Przeszkody: {obstacles or 'brak'}{status}"
