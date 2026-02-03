"""Storage utilities for Terminal Pet."""

import json
from pathlib import Path

# Pet home directory
PET_HOME = Path.home() / ".terminal-pet"
PET_FILE = PET_HOME / "pet.json"
GRAVEYARD_FILE = PET_HOME / "graveyard.json"


def ensure_pet_home():
    """Ensure pet home directory exists."""
    PET_HOME.mkdir(parents=True, exist_ok=True)


def save_pet_data(data: dict):
    """Save pet data to JSON file."""
    ensure_pet_home()
    with open(PET_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_pet_data() -> dict | None:
    """Load pet data from JSON file."""
    if not PET_FILE.exists():
        return None
    with open(PET_FILE) as f:
        return json.load(f)


def load_graveyard() -> list:
    """Load graveyard data."""
    if not GRAVEYARD_FILE.exists():
        return []
    with open(GRAVEYARD_FILE) as f:
        return json.load(f)


def save_graveyard(graveyard: list):
    """Save graveyard data."""
    ensure_pet_home()
    with open(GRAVEYARD_FILE, "w") as f:
        json.dump(graveyard, f, indent=2)


def add_to_graveyard(pet_data: dict):
    """Add a dead pet to the graveyard."""
    graveyard = load_graveyard()
    graveyard.append(pet_data)
    save_graveyard(graveyard)
