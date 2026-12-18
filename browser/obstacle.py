from dataclasses import dataclass


@dataclass(frozen=True)
class Obstacle:
    """One cactus group or bird, in game canvas pixels."""

    type: str
    x: int
    y: int
    width: int
    height: int
    distance: int  # Horizontal gap from the dinosaur's right edge.
