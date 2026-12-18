# Dino Script Bot

## Introduction

Dino Script is a Python bot that plays [Chrome Dino](https://chromedino.com/) automatically. Its goal is to keep the T-Rex running for as long as possible. As the game speeds up, the bot uses the distance to each obstacle and its height to decide when to jump, duck, or keep running.

I’m also using this project to learn how to work with an AI agent while developing software. The bot itself uses a set of rules to make decisions while playing game.

## Interfaces

The project uses Python abstract base classes to define what each component can do. For example, you can try a different decision strategy by passing another implementation of `GameLogicInterface` to `GameRunner`.

| Interface | Implementation | Responsibility |
| --- | --- | --- |
| [`ConfigProviderInterface`](env_provider/config_provider_interface.py) | [`EnvConfigProvider`](env_provider/env_config_provider.py) | Provides the game URL through `get_game_url()`. The current implementation reads `GAME_URL` from `.env`. |
| [`KeyboardHelperInterface`](keyboard_helper/keyboard_helper_interface.py) | [`PyAutoGuiKeyboardHelper`](keyboard_helper/py_auto_gui_keyboard_helper.py) | Presses, holds, and releases keys in the active desktop window. |
| [`BrowserInterface`](browser/browser_interface.py) | [`SeleniumBrowser`](browser/selenium_browser.py) | Opens the game, starts a round, reads the game state, sends jump and duck commands, and closes the browser session. |
| [`GameLogicInterface`](game_logic/game_logic_interface.py) | [`RuleBasedGameLogic`](game_logic/rule_based_game_logic.py) | Takes a `GameState` and returns one `GameAction` through `decide()`. |

## Run the bot

Install Chrome or Chromium and run these commands in your Python virtual environment.

```bash
python -m pip install -r requirements.txt
cp -n .env.example .env
python main.py
```

## Authorship

I designed the project structure and came up with the approach to solving the problem. Astra 6.3 generated the code.
