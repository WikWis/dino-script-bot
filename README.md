# 🦖 Dino Script Bot

A Python bot that plays [Chrome Dino](https://chromedino.com/) automatically. It reads the game state through Selenium and decides when to jump over cacti, duck under birds, or keep running as the game speeds up.

## ✨ Technologies

- `Python 3.10+`
- `Selenium WebDriver`

## 🚀 Features

- Automatic game startup in Chrome or Chromium
- Jump timing that adjusts to the running speed
- Different reactions to low, medium, and high-flying birds
- Faster landings between closely spaced obstacles
- Live score and obstacle distances on a single terminal line

## 📍 The Process

I built this project to learn how to work with an **AI coding agent**. I designed the project structure, wrote the interfaces, and chose a rule-based approach for playing the game. Implementation was generated using Astra 6.3.


### 🧩 Interfaces

| Interface | Implementation | Responsibility |
| --- | --- | --- |
| [`ConfigProviderInterface`](env_provider/config_provider_interface.py) | [`EnvConfigProvider`](env_provider/env_config_provider.py) | Reads `GAME_URL` from `.env`. |
| [`BrowserInterface`](browser/browser_interface.py) | [`SeleniumBrowser`](browser/selenium_browser.py) | Opens the game, reads its state, and sends keystrokes to the game tab. |
| [`GameLogicInterface`](game_logic/game_logic_interface.py) | [`GameLogic`](game_logic/game_logic.py) | Chooses an action based on speed, obstacle position, and the Dino's current movement. |
| [`TerminalLogOutputInterface`](terminal_log_output/terminal_log_output_interface.py) | [`FixedWidthTerminalLogOutput`](terminal_log_output/fixed_width_terminal_log_output.py) | Updates the score and obstacle information on one terminal line. |
| [`KeyboardHelperInterface`](keyboard_helper/keyboard_helper_interface.py) | [`PyAutoGuiKeyboardHelper`](keyboard_helper/py_auto_gui_keyboard_helper.py) | Provides optional desktop keyboard controls through PyAutoGUI. The game loop uses Selenium directly. |

## 🚦 Running the Project

```bash
# Clone project (alternatively you can download zip)
git clone https://github.com/WikWis/dino-script-bot.git
cd dino-script-bot

# Set up project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env

# Run project
python main.py
```

## 🎞️ Preview

![Dino Script Bot playing Chrome Dino](./img/preview.gif)
