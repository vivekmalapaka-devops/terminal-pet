"""Pet class and logic for Terminal Pet."""

import random
from datetime import datetime

from .constants import ASCII_ART, MESSAGES, NAMES
from .storage import (
    PET_FILE,
    PET_HOME,
    GRAVEYARD_FILE,
    save_pet_data,
    load_pet_data,
    load_graveyard,
    save_graveyard,
)


class Pet:
    """A virtual pet that lives in your terminal."""

    def __init__(self):
        self.name = ""
        self.born = None
        self.hunger = 100
        self.happiness = 100
        self.energy = 100
        self.alive = True
        self.stage = "egg"  # egg, baby, teen, adult
        self.last_interaction = None
        self.last_decay = None
        self.commits = 0
        self.tests_passed = 0
        self.tests_failed = 0
        self.times_fed = 0
        self.times_played = 0

    def to_dict(self):
        """Convert pet to dictionary for JSON serialization."""
        return {
            "name": self.name,
            "born": self.born.isoformat() if self.born else None,
            "hunger": self.hunger,
            "happiness": self.happiness,
            "energy": self.energy,
            "alive": self.alive,
            "stage": self.stage,
            "last_interaction": self.last_interaction.isoformat() if self.last_interaction else None,
            "last_decay": self.last_decay.isoformat() if self.last_decay else None,
            "commits": self.commits,
            "tests_passed": self.tests_passed,
            "tests_failed": self.tests_failed,
            "times_fed": self.times_fed,
            "times_played": self.times_played,
        }

    @classmethod
    def from_dict(cls, data):
        """Create pet from dictionary."""
        pet = cls()
        pet.name = data.get("name", "")
        pet.born = datetime.fromisoformat(data["born"]) if data.get("born") else None
        pet.hunger = data.get("hunger", 100)
        pet.happiness = data.get("happiness", 100)
        pet.energy = data.get("energy", 100)
        pet.alive = data.get("alive", True)
        pet.stage = data.get("stage", "egg")
        pet.last_interaction = datetime.fromisoformat(data["last_interaction"]) if data.get("last_interaction") else None
        pet.last_decay = datetime.fromisoformat(data["last_decay"]) if data.get("last_decay") else None
        pet.commits = data.get("commits", 0)
        pet.tests_passed = data.get("tests_passed", 0)
        pet.tests_failed = data.get("tests_failed", 0)
        pet.times_fed = data.get("times_fed", 0)
        pet.times_played = data.get("times_played", 0)
        return pet

    def save(self):
        """Save pet to JSON file."""
        save_pet_data(self.to_dict())

    @classmethod
    def load(cls):
        """Load pet from JSON file."""
        data = load_pet_data()
        if data is None:
            return None
        return cls.from_dict(data)

    def get_age_days(self):
        """Get pet age in days."""
        if not self.born:
            return 0
        return (datetime.now() - self.born).days

    def update_stage(self):
        """Update pet stage based on age."""
        if not self.alive:
            return None

        days = self.get_age_days()
        old_stage = self.stage

        if self.stage == "egg" and days >= 1:
            self.stage = "baby"
        elif self.stage == "baby" and days >= 7:
            self.stage = "teen"
        elif self.stage == "teen" and days >= 30:
            self.stage = "adult"

        if old_stage != self.stage:
            return f"{self.name} evolved into a {self.stage}!"
        return None

    def decay_stats(self):
        """Decay stats based on time passed since last decay."""
        if not self.alive or not self.last_decay:
            return

        now = datetime.now()
        hours_passed = (now - self.last_decay).total_seconds() / 3600

        # Decay rates per hour
        hunger_decay = 2
        happiness_decay = 1.5
        energy_decay = 1

        self.hunger = max(0, self.hunger - (hunger_decay * hours_passed))
        self.happiness = max(0, self.happiness - (happiness_decay * hours_passed))
        self.energy = max(0, self.energy - (energy_decay * hours_passed))

        self.last_decay = now

        # Check for death
        if self.hunger <= 0 or self.happiness <= 0:
            self.die()

    def die(self):
        """Pet dies. Move to graveyard."""
        self.alive = False
        self.add_to_graveyard()

    def add_to_graveyard(self):
        """Add pet to graveyard."""
        graveyard = load_graveyard()
        graveyard.append({
            "name": self.name,
            "born": self.born.isoformat() if self.born else None,
            "died": datetime.now().isoformat(),
            "age_days": self.get_age_days(),
            "stage": self.stage,
            "commits": self.commits,
            "cause": "starvation" if self.hunger <= 0 else "loneliness",
        })
        save_graveyard(graveyard)

    def get_mood(self):
        """Get current mood based on stats."""
        if not self.alive:
            return "dead"

        avg = (self.hunger + self.happiness + self.energy) / 3

        if self.energy < 20:
            return "sleeping"
        if self.hunger < 30:
            return "hungry"
        if avg < 40:
            return "sad"
        if avg > 70:
            return "happy"
        return "normal"

    def get_ascii_art(self):
        """Get ASCII art for current state."""
        if not self.alive and self.stage != "egg":
            # Show ghost if dead for more than a day
            if self.get_age_days() > 0:
                return ASCII_ART["ghost"]

        if self.stage == "egg":
            return ASCII_ART["egg"]

        mood = self.get_mood()
        return ASCII_ART.get(self.stage, ASCII_ART["baby"]).get(mood, ASCII_ART["baby"]["normal"])

    def get_message(self):
        """Get a random message based on mood."""
        mood = self.get_mood()
        messages = MESSAGES.get(mood, MESSAGES["normal"])
        return random.choice(messages)

    def feed(self, amount=20):
        """Feed the pet."""
        if not self.alive:
            return "Your pet is dead. Start a new one with: pet new"

        self.hunger = min(100, self.hunger + amount)
        self.times_fed += 1
        self.last_interaction = datetime.now()
        self.save()
        return f"*{self.name} munches happily* (+{amount} hunger)"

    def play(self):
        """Play with the pet."""
        if not self.alive:
            return "Your pet is dead. Start a new one with: pet new"

        if self.energy < 10:
            return f"{self.name} is too tired to play. Let them rest."

        self.happiness = min(100, self.happiness + 15)
        self.energy = max(0, self.energy - 10)
        self.times_played += 1
        self.last_interaction = datetime.now()
        self.save()
        return f"*{self.name} plays excitedly* (+15 happiness, -10 energy)"

    def rest(self):
        """Let the pet rest."""
        if not self.alive:
            return "Your pet is dead. Start a new one with: pet new"

        self.energy = min(100, self.energy + 30)
        self.last_interaction = datetime.now()
        self.save()
        return f"*{self.name} takes a nap* (+30 energy)"

    def on_commit(self):
        """Called when user makes a git commit."""
        if not self.alive:
            return

        self.hunger = min(100, self.hunger + 10)
        self.happiness = min(100, self.happiness + 5)
        self.commits += 1
        self.last_interaction = datetime.now()
        self.save()

    def on_test_pass(self):
        """Called when tests pass."""
        if not self.alive:
            return

        self.happiness = min(100, self.happiness + 15)
        self.tests_passed += 1
        self.last_interaction = datetime.now()
        self.save()

    def on_test_fail(self):
        """Called when tests fail."""
        if not self.alive:
            return

        self.happiness = max(0, self.happiness - 5)
        self.tests_failed += 1
        self.last_interaction = datetime.now()
        self.save()


def create_new_pet(name=None):
    """Create a new pet."""
    pet = Pet()
    pet.name = name or random.choice(NAMES)
    pet.born = datetime.now()
    pet.last_interaction = datetime.now()
    pet.last_decay = datetime.now()
    pet.save()
    return pet
