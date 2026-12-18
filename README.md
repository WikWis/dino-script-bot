# Dino Script Bot

## Introduction

Dino Script is a Python bot that plays [Chrome Dino](https://chromedino.com/) automatically. Its goal is to keep the Dino running for as long as possible.

I’m also using this project to learn how to work with an AI agent while developing software.

## Interfaces

The project uses Python abstract base classes to define what each component can do.

| Interface | Implementation | Responsibility |
| --- | --- | --- |
| [`ConfigProviderInterface`](env_provider/config_provider_interface.py) | [`EnvConfigProvider`](env_provider/env_config_provider.py) | Provides the game URL through `get_game_url()`. The current implementation reads `GAME_URL` from `.env`. |
| [`KeyboardHelperInterface`](keyboard_helper/keyboard_helper_interface.py) | [`PyAutoGuiKeyboardHelper`](keyboard_helper/py_auto_gui_keyboard_helper.py) | Presses, holds, and releases keys in the active desktop window. |
| [`BrowserInterface`](browser/browser_interface.py) | [`SeleniumBrowser`](browser/selenium_browser.py) | Opens the game, starts a round, reads the game state, sends jump and duck commands, and closes the browser session. |
| [`GameLogicInterface`](game_logic/game_logic_interface.py) | [`GameLogic`](game_logic/game_logic.py) | Takes a `GameState` and returns one `GameAction` through `decide()`. |
| [`TerminalLogOutputInterface`](terminal_log_output/terminal_log_output_interface.py) | [`FixedWidthTerminalLogOutput`](terminal_log_output/fixed_width_terminal_log_output.py) | Updates a single terminal line through `print(message)`. The default width is 100 characters and shrinks to fit narrower terminals. |

## Requirements

Requirements to run:

- Python 3.10
- Browser: Chrome or Chromium

## Run the bot

```bash
# Clone project (alternatively you can download zip)
git clone https://github.com/WikWis/dino-script-bot.git dino-script-bot
cd dino-script-bot

# Set up project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env

# Run project
python main.py
```

## Authorship

I designed the project structure and came up with the approach to solving the problem (wrote interfaces). Astra 6.3 generated the code.
