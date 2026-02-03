"""Board games for Terminal Pet."""

import random

from .base import BaseGame, GameResult, GameOutcome
from ..constants import Colors


class TicTacToeGame(BaseGame):
    """Tic-tac-toe against your pet."""

    name = "Tic-Tac-Toe"
    description = "Classic game against your pet"
    energy_cost = 10
    win_happiness = 20
    lose_happiness = -5
    draw_happiness = 10

    def play(self) -> GameOutcome:
        board = [" "] * 9
        player = "X"
        pet = "O"

        print(f"\n    {Colors.BRIGHT_CYAN}❌⭕ Tic-Tac-Toe{Colors.RESET}")
        print(f"    {Colors.DIM}You are X, pet is O{Colors.RESET}")
        print(f"    {Colors.DIM}Enter position 1-9:{Colors.RESET}")
        print()
        self._show_positions()

        while True:
            # Player move
            self._print_board(board)

            valid_move = False
            while not valid_move:
                try:
                    move = input(f"\n    {Colors.BRIGHT_YELLOW}Your move (1-9):{Colors.RESET} ").strip()
                    move_idx = int(move) - 1
                    if 0 <= move_idx <= 8 and board[move_idx] == " ":
                        board[move_idx] = player
                        valid_move = True
                    else:
                        print(f"    {Colors.RED}Invalid move! Pick an empty spot 1-9{Colors.RESET}")
                except (ValueError, EOFError):
                    print(f"    {Colors.RED}Enter a number 1-9{Colors.RESET}")

            winner = self._check_winner(board)
            if winner:
                self._print_board(board)
                return GameOutcome(
                    result=GameResult.WIN,
                    happiness_delta=self.win_happiness,
                    energy_cost=self.energy_cost,
                    message="You won! Great strategy!"
                )

            if self._is_board_full(board):
                self._print_board(board)
                return GameOutcome(
                    result=GameResult.DRAW,
                    happiness_delta=self.draw_happiness,
                    energy_cost=self.energy_cost,
                    message="It's a draw! Well played!"
                )

            # Pet move (simple AI)
            pet_move = self._get_best_move(board, pet, player)
            board[pet_move] = pet
            print(f"    {Colors.DIM}Pet plays position {pet_move + 1}{Colors.RESET}")

            winner = self._check_winner(board)
            if winner:
                self._print_board(board)
                return GameOutcome(
                    result=GameResult.LOSE,
                    happiness_delta=self.lose_happiness,
                    energy_cost=self.energy_cost,
                    message="Pet won! They're getting smarter!"
                )

            if self._is_board_full(board):
                self._print_board(board)
                return GameOutcome(
                    result=GameResult.DRAW,
                    happiness_delta=self.draw_happiness,
                    energy_cost=self.energy_cost,
                    message="It's a draw! Well played!"
                )

    def _show_positions(self):
        """Show position numbers."""
        print(f"    {Colors.DIM}┌───┬───┬───┐{Colors.RESET}")
        print(f"    {Colors.DIM}│ 1 │ 2 │ 3 │{Colors.RESET}")
        print(f"    {Colors.DIM}├───┼───┼───┤{Colors.RESET}")
        print(f"    {Colors.DIM}│ 4 │ 5 │ 6 │{Colors.RESET}")
        print(f"    {Colors.DIM}├───┼───┼───┤{Colors.RESET}")
        print(f"    {Colors.DIM}│ 7 │ 8 │ 9 │{Colors.RESET}")
        print(f"    {Colors.DIM}└───┴───┴───┘{Colors.RESET}")

    def _print_board(self, board):
        """Display the current board."""
        def cell(c):
            if c == "X":
                return f"{Colors.BRIGHT_GREEN}X{Colors.RESET}"
            elif c == "O":
                return f"{Colors.BRIGHT_RED}O{Colors.RESET}"
            return " "

        print()
        print(f"    ┌───┬───┬───┐")
        print(f"    │ {cell(board[0])} │ {cell(board[1])} │ {cell(board[2])} │")
        print(f"    ├───┼───┼───┤")
        print(f"    │ {cell(board[3])} │ {cell(board[4])} │ {cell(board[5])} │")
        print(f"    ├───┼───┼───┤")
        print(f"    │ {cell(board[6])} │ {cell(board[7])} │ {cell(board[8])} │")
        print(f"    └───┴───┴───┘")

    def _check_winner(self, board) -> str | None:
        """Check for a winner."""
        winning_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]  # diagonals
        ]
        for combo in winning_combos:
            if board[combo[0]] == board[combo[1]] == board[combo[2]] != " ":
                return board[combo[0]]
        return None

    def _is_board_full(self, board) -> bool:
        """Check if board is full."""
        return " " not in board

    def _get_best_move(self, board, pet, player) -> int:
        """Simple AI: block wins, take wins, or random."""
        # Check if pet can win
        for i in range(9):
            if board[i] == " ":
                board[i] = pet
                if self._check_winner(board) == pet:
                    board[i] = " "
                    return i
                board[i] = " "

        # Block player win
        for i in range(9):
            if board[i] == " ":
                board[i] = player
                if self._check_winner(board) == player:
                    board[i] = " "
                    return i
                board[i] = " "

        # Take center if available
        if board[4] == " ":
            return 4

        # Take a corner
        corners = [0, 2, 6, 8]
        random.shuffle(corners)
        for c in corners:
            if board[c] == " ":
                return c

        # Take any available
        empty = [i for i in range(9) if board[i] == " "]
        return random.choice(empty)


class HangmanGame(BaseGame):
    """Hangman with programming words."""

    name = "Hangman"
    description = "Guess the programming word"
    energy_cost = 10
    win_happiness = 20
    lose_happiness = -5

    WORDS = [
        "python", "javascript", "function", "variable", "class",
        "module", "import", "exception", "iterator", "decorator",
        "algorithm", "recursion", "database", "framework", "testing",
        "compile", "debug", "syntax", "boolean", "integer",
        "string", "array", "object", "method", "interface",
        "callback", "promise", "async", "thread", "memory",
        "pointer", "struct", "enum", "generic", "lambda",
    ]

    HANGMAN_STAGES = [
        """
           ┌───┐
           │
           │
           │
           │
        ───┴───""",
        """
           ┌───┐
           │   O
           │
           │
           │
        ───┴───""",
        """
           ┌───┐
           │   O
           │   │
           │
           │
        ───┴───""",
        """
           ┌───┐
           │   O
           │  /│
           │
           │
        ───┴───""",
        """
           ┌───┐
           │   O
           │  /│\\
           │
           │
        ───┴───""",
        """
           ┌───┐
           │   O
           │  /│\\
           │  /
           │
        ───┴───""",
        """
           ┌───┐
           │   O
           │  /│\\
           │  / \\
           │
        ───┴───""",
    ]

    def play(self) -> GameOutcome:
        word = random.choice(self.WORDS)
        guessed = set()
        wrong_guesses = 0
        max_wrong = len(self.HANGMAN_STAGES) - 1

        print(f"\n    {Colors.BRIGHT_CYAN}📝 Hangman - Programming Edition{Colors.RESET}")
        print(f"    {Colors.DIM}Guess the programming word!{Colors.RESET}\n")

        while wrong_guesses < max_wrong:
            self._display(word, guessed, wrong_guesses)

            # Check win condition
            if all(c in guessed for c in word):
                return GameOutcome(
                    result=GameResult.WIN,
                    happiness_delta=self.win_happiness,
                    energy_cost=self.energy_cost,
                    message=f"You got it! The word was '{word}'!"
                )

            try:
                guess = input(f"    {Colors.BRIGHT_YELLOW}Guess a letter:{Colors.RESET} ").strip().lower()
            except EOFError:
                guess = ""

            if len(guess) != 1 or not guess.isalpha():
                print(f"    {Colors.RED}Enter a single letter!{Colors.RESET}")
                continue

            if guess in guessed:
                print(f"    {Colors.YELLOW}Already guessed '{guess}'!{Colors.RESET}")
                continue

            guessed.add(guess)

            if guess not in word:
                wrong_guesses += 1
                print(f"    {Colors.RED}'{guess}' is not in the word!{Colors.RESET}")
            else:
                print(f"    {Colors.GREEN}'{guess}' is correct!{Colors.RESET}")

        # Lost
        self._display(word, guessed, wrong_guesses)
        return GameOutcome(
            result=GameResult.LOSE,
            happiness_delta=self.lose_happiness,
            energy_cost=self.energy_cost,
            message=f"Game over! The word was '{word}'."
        )

    def _display(self, word, guessed, wrong_guesses):
        """Display current game state."""
        # Show hangman
        for line in self.HANGMAN_STAGES[wrong_guesses].split('\n'):
            print(f"    {Colors.DIM}{line}{Colors.RESET}")

        # Show word progress
        display_word = " ".join(
            f"{Colors.BRIGHT_GREEN}{c}{Colors.RESET}" if c in guessed else "_"
            for c in word
        )
        print(f"\n    Word: {display_word}")

        # Show guessed letters
        wrong_letters = [c for c in guessed if c not in word]
        if wrong_letters:
            print(f"    {Colors.RED}Wrong: {' '.join(sorted(wrong_letters))}{Colors.RESET}")

        print(f"    {Colors.DIM}Tries left: {len(self.HANGMAN_STAGES) - 1 - wrong_guesses}{Colors.RESET}")
        print()
