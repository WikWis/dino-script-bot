from browser import GameState


class GameStatusFormatter:
    @staticmethod
    def format(state: GameState) -> str:
        status = " | Koniec gry" if state.crashed else ""
        obstacles = ", ".join(
            f"{item.type} {item.distance} px (x={item.x}, y={item.y})"
            for item in state.obstacles
        )
        return f"Wynik: {state.score}{status} | {obstacles or 'Przeszkody: brak'}"
