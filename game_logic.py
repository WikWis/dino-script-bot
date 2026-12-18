from abc import ABC, abstractmethod
from enum import Enum

from browser import GameState, Obstacle


class GameAction(Enum):
    RUN = "run"
    JUMP = "jump"
    DUCK = "duck"


class GameLogicInterface(ABC):
    @abstractmethod
    def decide(self, state: GameState) -> GameAction:
        """Choose the action for the current frame."""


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


class RuleBasedGameLogic(GameLogic):
    # Chrome Dino reports speed in pixels per nominal frame (60 FPS).
    REACTION_FRAMES = 11
    LANDING_LEAD_FRAMES = 4
    CLOSE_GAP_FRAMES = 22
    STANDING_TOP = 93
    DUCKING_TOP = 115

    def _in_air(self, state: GameState) -> GameAction:
        # Down in mid-air accelerates the descent. Start only near the
        # trailing edge of the current obstacle when another one is close.
        if state.fast_falling:
            return GameAction.DUCK
        clearing = any(
            0 < item.distance + item.width + state.dino_width
            <= state.speed * self.LANDING_LEAD_FRAMES
            for item in state.obstacles
        )
        if clearing and any(
            0 < item.distance <= state.speed * self.CLOSE_GAP_FRAMES
            for item in state.obstacles
        ):
            return GameAction.DUCK
        return GameAction.RUN

    def _action_for_obstacle(self, state: GameState, obstacle: Obstacle) -> GameAction:
        if obstacle.distance > state.speed * self.REACTION_FRAMES:
            return GameAction.RUN

        if obstacle.type == "PTERODACTYL":
            bottom = obstacle.y + obstacle.height
            if bottom <= self.STANDING_TOP:
                return GameAction.RUN
            if bottom <= self.DUCKING_TOP:
                return GameAction.DUCK
        elif obstacle.type not in ("CACTUS_SMALL", "CACTUS_LARGE"):
            return GameAction.RUN

        return GameAction.JUMP
