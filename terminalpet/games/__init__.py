"""Mini-games module for Terminal Pet."""

from .base import BaseGame, GameResult, GameOutcome
from .quick import NumberGuessingGame, RockPaperScissorsGame
from .board import TicTacToeGame, HangmanGame

# Game registry
GAMES = {
    "guess": NumberGuessingGame(),
    "number": NumberGuessingGame(),
    "rps": RockPaperScissorsGame(),
    "rock": RockPaperScissorsGame(),
    "ttt": TicTacToeGame(),
    "tictactoe": TicTacToeGame(),
    "tic-tac-toe": TicTacToeGame(),
    "hangman": HangmanGame(),
    "word": HangmanGame(),
}


def get_game(name: str) -> BaseGame | None:
    """Get a game by name."""
    return GAMES.get(name.lower())


def show_games_menu():
    """Show available games."""
    from ..constants import Colors

    print(f"""
    {Colors.BRIGHT_CYAN}╭─────────────────────────────────────╮
    │      {Colors.BRIGHT_MAGENTA}🎮 Mini-Games 🎮{Colors.BRIGHT_CYAN}              │
    ╰─────────────────────────────────────╯{Colors.RESET}

    {Colors.BRIGHT_YELLOW}Quick Games (5 energy):{Colors.RESET}
      {Colors.GREEN}pet game guess{Colors.RESET}     Guess a number 1-10 (3 tries)
      {Colors.GREEN}pet game rps{Colors.RESET}       Rock-paper-scissors (best of 3)

    {Colors.BRIGHT_YELLOW}Board Games (10-15 energy):{Colors.RESET}
      {Colors.GREEN}pet game ttt{Colors.RESET}       Tic-tac-toe vs your pet
      {Colors.GREEN}pet game hangman{Colors.RESET}   Guess the programming word

    {Colors.DIM}Win games to boost your pet's happiness!{Colors.RESET}
    {Colors.DIM}Lose and they'll feel a bit down.{Colors.RESET}
    """)


__all__ = [
    "BaseGame",
    "GameResult",
    "GameOutcome",
    "get_game",
    "show_games_menu",
    "NumberGuessingGame",
    "RockPaperScissorsGame",
    "TicTacToeGame",
    "HangmanGame",
]
