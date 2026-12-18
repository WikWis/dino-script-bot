import time

from .keyboard_helper_interface import KeyboardHelperInterface


class PyAutoGuiKeyboardHelper(KeyboardHelperInterface):
    """Send keystrokes to the currently active window."""

    def __init__(self) -> None:
        import pyautogui

        self._keyboard = pyautogui

    def press(self, key: str) -> None:
        self._keyboard.press(key)

    def key_down(self, key: str) -> None:
        self._keyboard.keyDown(key)

    def key_up(self, key: str) -> None:
        self._keyboard.keyUp(key)

    def hold(self, key: str, duration: float) -> None:
        """Hold a key for the given number of seconds."""
        if duration < 0:
            raise ValueError("Duration cannot be negative.")

        self.key_down(key)
        try:
            time.sleep(duration)
        finally:
            self.key_up(key)
