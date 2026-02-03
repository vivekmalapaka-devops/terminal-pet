"""Base game framework for Terminal Pet mini-games."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..pet import Pet


class GameResult(Enum):
    """Result of a game."""
    WIN = "win"
    LOSE = "lose"
    DRAW = "draw"


@dataclass
class GameOutcome:
    """Result of playing a game."""
    result: GameResult
    happiness_delta: int
    energy_cost: int
    message: str


class BaseGame(ABC):
    """Abstract base class for all mini-games."""

    name: str = "Game"
    description: str = "A mini-game"
    energy_cost: int = 10

    # Rewards/penalties
    win_happiness: int = 20
    lose_happiness: int = -5
    draw_happiness: int = 5

    @abstractmethod
    def play(self) -> GameOutcome:
        """Run the game and return outcome."""
        pass

    def can_play(self, pet: 'Pet') -> tuple[bool, str]:
        """Check if pet has enough energy to play."""
        if pet.energy < self.energy_cost:
            return False, f"{pet.name} is too tired to play. Need {self.energy_cost} energy, have {int(pet.energy)}."
        return True, ""

    def apply_outcome(self, pet: 'Pet', outcome: GameOutcome):
        """Apply game outcome to pet stats."""
        from datetime import datetime

        pet.happiness = max(0, min(100, pet.happiness + outcome.happiness_delta))
        pet.energy = max(0, pet.energy - outcome.energy_cost)
        pet.times_played += 1
        pet.last_interaction = datetime.now()
        pet.save()
