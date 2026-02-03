"""Quick mini-games for Terminal Pet."""

import random

from .base import BaseGame, GameResult, GameOutcome
from ..constants import Colors


class NumberGuessingGame(BaseGame):
    """Guess a number between 1 and 10 in 3 tries."""

    name = "Number Guessing"
    description = "Guess a number between 1 and 10"
    energy_cost = 5
    win_happiness = 15
    lose_happiness = -3

    def play(self) -> GameOutcome:
        target = random.randint(1, 10)
        tries = 3

        print(f"\n    {Colors.BRIGHT_CYAN}🔢 Number Guessing Game{Colors.RESET}")
        print(f"    {Colors.DIM}I'm thinking of a number between 1 and 10.{Colors.RESET}")
        print(f"    {Colors.DIM}You have {tries} tries.{Colors.RESET}\n")

        for attempt in range(1, tries + 1):
            try:
                guess = input(f"    {Colors.BRIGHT_YELLOW}Guess #{attempt}:{Colors.RESET} ").strip()
                guess_num = int(guess)
            except (ValueError, EOFError):
                print(f"    {Colors.RED}Please enter a number!{Colors.RESET}")
                continue

            if guess_num == target:
                return GameOutcome(
                    result=GameResult.WIN,
                    happiness_delta=self.win_happiness,
                    energy_cost=self.energy_cost,
                    message=f"Correct! The number was {target}!"
                )
            elif guess_num < target:
                print(f"    {Colors.DIM}Higher!{Colors.RESET}")
            else:
                print(f"    {Colors.DIM}Lower!{Colors.RESET}")

        return GameOutcome(
            result=GameResult.LOSE,
            happiness_delta=self.lose_happiness,
            energy_cost=self.energy_cost,
            message=f"Out of tries! The number was {target}."
        )


class RockPaperScissorsGame(BaseGame):
    """Rock-paper-scissors, best of 3."""

    name = "Rock Paper Scissors"
    description = "Best of 3 against your pet"
    energy_cost = 5
    win_happiness = 15
    lose_happiness = -3

    CHOICES = ["rock", "paper", "scissors"]
    WINS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    EMOJIS = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}

    def play(self) -> GameOutcome:
        player_wins = 0
        pet_wins = 0
        rounds_needed = 2

        print(f"\n    {Colors.BRIGHT_CYAN}✊✋✌️ Rock Paper Scissors - Best of 3!{Colors.RESET}")
        print(f"    {Colors.DIM}Enter: rock, paper, or scissors (or r/p/s){Colors.RESET}\n")

        while player_wins < rounds_needed and pet_wins < rounds_needed:
            try:
                choice = input(f"    {Colors.BRIGHT_YELLOW}Your choice:{Colors.RESET} ").strip().lower()
            except EOFError:
                choice = ""

            # Handle abbreviations
            choice = {"r": "rock", "p": "paper", "s": "scissors"}.get(choice, choice)

            if choice not in self.CHOICES:
                print(f"    {Colors.RED}Invalid! Use rock, paper, or scissors{Colors.RESET}")
                continue

            pet_choice = random.choice(self.CHOICES)

            print(f"    {Colors.DIM}You:{Colors.RESET} {self.EMOJIS[choice]} {choice}")
            print(f"    {Colors.DIM}Pet:{Colors.RESET} {self.EMOJIS[pet_choice]} {pet_choice}")

            if choice == pet_choice:
                print(f"    {Colors.BRIGHT_YELLOW}Draw!{Colors.RESET}")
            elif self.WINS[choice] == pet_choice:
                print(f"    {Colors.BRIGHT_GREEN}You win this round!{Colors.RESET}")
                player_wins += 1
            else:
                print(f"    {Colors.BRIGHT_RED}Pet wins this round!{Colors.RESET}")
                pet_wins += 1

            print(f"    {Colors.DIM}Score: You {player_wins} - {pet_wins} Pet{Colors.RESET}\n")

        if player_wins > pet_wins:
            return GameOutcome(
                result=GameResult.WIN,
                happiness_delta=self.win_happiness,
                energy_cost=self.energy_cost,
                message=f"You won {player_wins}-{pet_wins}! Great game!"
            )
        else:
            return GameOutcome(
                result=GameResult.LOSE,
                happiness_delta=self.lose_happiness,
                energy_cost=self.energy_cost,
                message=f"Pet won {pet_wins}-{player_wins}. Better luck next time!"
            )
