from abc import abstractmethod

from browser import GameState, Obstacle

from .game_action import GameAction
from .game_logic_interface import GameLogicInterface


class GameLogic(GameLogicInterface):
    def decide(self, state: GameState) -> GameAction:
        if state.crashed:
            return GameAction.RUN
        if state.jumping:
            return self._in_air(state)

        for obstacle in sorted(state.obstacles, key=lambda item: item.distance):
            # A negative gap can still mean the bird overlaps the dinosaur.
            if obstacle.distance + obstacle.width + state.dino_width <= 0:
                continue
            action = self._action_for_obstacle(state, obstacle)
            if action != GameAction.RUN:
                return action

        return GameAction.RUN

    def _in_air(self, state: GameState) -> GameAction:
        return GameAction.RUN

    @abstractmethod
    def _action_for_obstacle(self, state: GameState, obstacle: Obstacle) -> GameAction:
        """Choose how to handle a single obstacle."""
