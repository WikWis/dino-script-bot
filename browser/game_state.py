from dataclasses import dataclass

from .obstacle import Obstacle


@dataclass(frozen=True)
class GameState:
    score: int
    obstacles: tuple[Obstacle, ...]
    crashed: bool
    speed: float = 6.0
    jumping: bool = False
    dino_width: int = 44
    fast_falling: bool = False
