from abc import ABC, abstractmethod
from dataclasses import dataclass
from shutil import which

from selenium import webdriver
from selenium.common.exceptions import InvalidSessionIdException, NoSuchWindowException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


@dataclass(frozen=True)
class Obstacle:
    """One cactus group or bird, in game canvas pixels."""

    type: str
    x: int
    y: int
    width: int
    height: int
    distance: int  # Horizontal gap from the dinosaur's right edge.


@dataclass(frozen=True)
class GameState:
    score: int
    obstacles: tuple[Obstacle, ...]
    crashed: bool
    speed: float = 6.0
    jumping: bool = False
    dino_width: int = 44
    fast_falling: bool = False


class BrowserInterface(ABC):
    @abstractmethod
    def open_game(self, url: str) -> None:
        """Open the game and wait until it is ready."""

    @abstractmethod
    def start_game(self) -> None:
        """Start the game in the controlled tab."""

    @abstractmethod
    def jump(self) -> None:
        """Send a single jump command."""

    @abstractmethod
    def set_ducking(self, enabled: bool) -> None:
        """Hold or release the down arrow in the game."""

    @abstractmethod
    def get_game_state(self) -> GameState | None:
        """Read one frame, or return None if the browser was closed."""

    @abstractmethod
    def close(self) -> None:
        """Close the browser session."""


class SeleniumBrowser(BrowserInterface):
    # Read the score and obstacles together so they refer to the same frame.
    _READ_STATE = """
        const game = window.Runner.instance_;
        const rightEdge = game.tRex.xPos + game.tRex.config.WIDTH;
        return {
            score: game.distanceMeter.getActualDistance(Math.ceil(game.distanceRan)),
            crashed: game.crashed,
            speed: game.currentSpeed,
            jumping: game.tRex.jumping,
            dino_width: game.tRex.config.WIDTH,
            fast_falling: game.tRex.speedDrop,
            obstacles: game.horizon.obstacles.map(obstacle => ({
                type: obstacle.typeConfig.type,
                x: obstacle.xPos,
                y: obstacle.yPos,
                width: obstacle.width,
                height: obstacle.typeConfig.height,
                distance: obstacle.xPos - rightEdge
            }))
        };
    """

    def __init__(self, options: webdriver.ChromeOptions | None = None) -> None:
        if options is None:
            options = webdriver.ChromeOptions()
            options.page_load_strategy = "eager"
        # Ubuntu's Chromium snap ships a driver under a nonstandard name.
        driver_path = which("chromedriver") or which("chromium.chromedriver")
        self._driver = webdriver.Chrome(service=Service(driver_path), options=options)

    def open_game(self, url: str) -> None:
        self._driver.get(url)
        WebDriverWait(self._driver, 15).until(
            lambda driver: driver.execute_script("""
                const game = window.Runner?.instance_;
                return !!(game?.tRex && game.distanceMeter && game.horizon?.obstacles);
            """),
            message="Nie udało się odczytać stanu gry Chrome Dino.",
        )

    def start_game(self) -> None:
        self._driver.find_element(By.TAG_NAME, "body").send_keys(Keys.SPACE)

    def jump(self) -> None:
        webdriver.ActionChains(self._driver).send_keys(Keys.SPACE).perform()

    def set_ducking(self, enabled: bool) -> None:
        actions = webdriver.ActionChains(self._driver)
        if enabled:
            actions.key_down(Keys.ARROW_DOWN)
        else:
            actions.key_up(Keys.ARROW_DOWN)
        actions.perform()

    def get_game_state(self) -> GameState | None:
        try:
            state = self._driver.execute_script(self._READ_STATE)
        except (InvalidSessionIdException, NoSuchWindowException):
            return None

        if state is None:
            return None

        return GameState(
            score=state["score"],
            obstacles=tuple(Obstacle(**item) for item in state["obstacles"]),
            crashed=state["crashed"],
            speed=state["speed"],
            jumping=state["jumping"],
            dino_width=state["dino_width"],
            fast_falling=state["fast_falling"],
        )

    def close(self) -> None:
        self._driver.quit()
