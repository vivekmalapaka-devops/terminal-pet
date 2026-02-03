"""Storage utilities for Terminal Pet."""

import json
import uuid
from pathlib import Path

# Pet home directory
PET_HOME = Path.home() / ".terminal-pet"
PET_FILE = PET_HOME / "pet.json"  # Legacy single-pet file
PETS_FILE = PET_HOME / "pets.json"  # New multi-pet file
GRAVEYARD_FILE = PET_HOME / "graveyard.json"

STORAGE_VERSION = 2


def ensure_pet_home():
    """Ensure pet home directory exists."""
    PET_HOME.mkdir(parents=True, exist_ok=True)


def generate_pet_id() -> str:
    """Generate a unique pet ID."""
    return str(uuid.uuid4())[:8]


def _migrate_single_to_multi() -> dict | None:
    """Migrate old single-pet format to multi-pet format."""
    if not PET_FILE.exists():
        return None

    with open(PET_FILE) as f:
        old_data = json.load(f)

    # Generate ID for existing pet
    pet_id = generate_pet_id()
    old_data["id"] = pet_id
    old_data["species"] = old_data.get("species", "cat")  # Default to cat

    # Create new multi-pet structure
    new_data = {
        "version": STORAGE_VERSION,
        "active_pet": pet_id,
        "pets": {
            pet_id: old_data
        }
    }

    # Save new format
    save_all_pets(new_data)

    # Rename old file as backup
    backup_file = PET_HOME / "pet.json.backup"
    PET_FILE.rename(backup_file)

    return new_data


def load_all_pets() -> dict:
    """Load all pets from pets.json, handling migration if needed."""
    # Check if we need to migrate
    if PET_FILE.exists() and not PETS_FILE.exists():
        migrated = _migrate_single_to_multi()
        if migrated:
            return migrated

    if not PETS_FILE.exists():
        return {
            "version": STORAGE_VERSION,
            "active_pet": None,
            "pets": {}
        }

    with open(PETS_FILE) as f:
        return json.load(f)


def save_all_pets(data: dict):
    """Save all pets to pets.json."""
    ensure_pet_home()
    data["version"] = STORAGE_VERSION
    with open(PETS_FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_active_pet_id() -> str | None:
    """Get the currently active pet's ID."""
    data = load_all_pets()
    return data.get("active_pet")


def set_active_pet_id(pet_id: str):
    """Set the active pet ID."""
    data = load_all_pets()
    if pet_id in data["pets"]:
        data["active_pet"] = pet_id
        save_all_pets(data)
        return True
    return False


def get_pet_by_id(pet_id: str) -> dict | None:
    """Get a pet's data by ID."""
    data = load_all_pets()
    return data["pets"].get(pet_id)


def get_pet_by_name(name: str) -> tuple[str, dict] | tuple[None, None]:
    """Get a pet's ID and data by name (case-insensitive partial match)."""
    data = load_all_pets()
    name_lower = name.lower()

    # First try exact match
    for pet_id, pet_data in data["pets"].items():
        if pet_data.get("name", "").lower() == name_lower:
            return pet_id, pet_data

    # Then try partial match
    for pet_id, pet_data in data["pets"].items():
        if name_lower in pet_data.get("name", "").lower():
            return pet_id, pet_data

    return None, None


def save_pet(pet_id: str, pet_data: dict):
    """Save a single pet's data."""
    data = load_all_pets()
    pet_data["id"] = pet_id
    data["pets"][pet_id] = pet_data
    save_all_pets(data)


def delete_pet(pet_id: str):
    """Delete a pet by ID."""
    data = load_all_pets()
    if pet_id in data["pets"]:
        del data["pets"][pet_id]
        # If deleted pet was active, clear active or set to another
        if data["active_pet"] == pet_id:
            remaining = list(data["pets"].keys())
            data["active_pet"] = remaining[0] if remaining else None
        save_all_pets(data)
        return True
    return False


def list_all_pets() -> list[tuple[str, dict, bool]]:
    """List all pets with their IDs and active status."""
    data = load_all_pets()
    active_id = data.get("active_pet")
    result = []
    for pet_id, pet_data in data["pets"].items():
        is_active = pet_id == active_id
        result.append((pet_id, pet_data, is_active))
    return result


# Legacy functions for backward compatibility
def save_pet_data(data: dict):
    """Save pet data - now saves to multi-pet structure."""
    pet_id = data.get("id")
    if not pet_id:
        pet_id = generate_pet_id()
        data["id"] = pet_id

    all_data = load_all_pets()
    all_data["pets"][pet_id] = data

    # Set as active if no active pet
    if not all_data.get("active_pet"):
        all_data["active_pet"] = pet_id

    save_all_pets(all_data)


def load_pet_data() -> dict | None:
    """Load active pet data - for backward compatibility."""
    data = load_all_pets()
    active_id = data.get("active_pet")
    if active_id and active_id in data["pets"]:
        return data["pets"][active_id]
    return None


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
