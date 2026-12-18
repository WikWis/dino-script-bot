from shutil import which

from selenium import webdriver
from selenium.common.exceptions import (
    InvalidSessionIdException,
    NoAlertPresentException,
    NoSuchWindowException,
    UnexpectedAlertPresentException,
)
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

from .browser_interface import BrowserInterface
from .game_state import GameState
from .obstacle import Obstacle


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
        # Close leaderboard alerts without interrupting the next WebDriver command.
        if options.unhandled_prompt_behavior is None:
            options.unhandled_prompt_behavior = "dismiss"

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

    def _dismiss_alert(self) -> bool:
        try:
            self._driver.switch_to.alert.dismiss()
        except NoAlertPresentException:
            return False
        return True

    def _read_state(self) -> dict | None:
        for _ in range(3):
            try:
                state = self._driver.execute_script(self._READ_STATE)
            except UnexpectedAlertPresentException:
                # Chrome may already have dismissed the alert before reporting it.
                self._dismiss_alert()
                continue

            # An alert opened during script execution can also produce a null result.
            if state is not None or not self._dismiss_alert():
                return state
        return None

    def get_game_state(self) -> GameState | None:
        try:
            state = self._read_state()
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
