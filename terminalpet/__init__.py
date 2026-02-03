"""Terminal Pet - A tamagotchi that lives in your terminal."""

from .pet import Pet, create_new_pet
from .constants import Colors

__version__ = "1.0.0"
__all__ = ["Pet", "create_new_pet", "Colors"]
