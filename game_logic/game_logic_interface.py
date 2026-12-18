from abc import ABC, abstractmethod

from browser import GameState

from .game_action import GameAction


class GameLogicInterface(ABC):
    @abstractmethod
    def decide(self, state: GameState) -> GameAction:
        """Choose the action for the current frame."""
