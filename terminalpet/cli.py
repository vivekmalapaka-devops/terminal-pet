#!/usr/bin/env python3
"""CLI entry point for Terminal Pet."""

import json
import random
import subprocess
import sys

from .constants import Colors, NAMES
from .pet import Pet, create_new_pet
from .display import display_pet, show_stats, show_graveyard, show_help, show_pet_list
from .animations import (
    animate_eating,
    animate_playing,
    animate_sleeping,
    animate_test_pass,
    animate_test_fail,
    animate_new_pet,
)
from .hooks import setup_hooks
from .species import list_species, SPECIES
from .storage import list_all_pets, load_all_pets, save_all_pets, delete_pet, get_pet_by_name, get_pet_by_id


def main():
    """Main CLI entry point."""
    args = sys.argv[1:]

    if not args:
        # Default: show pet
        pet = Pet.load()
        if not pet:
            print(f"\n    {Colors.YELLOW}You don't have a pet yet!{Colors.RESET}")
            print(f"    {Colors.DIM}Use 'pet new [name]' to adopt one.{Colors.RESET}\n")
            return
        display_pet(pet)
        return

    cmd = args[0].lower()

    if cmd == "new":
        # Check if name provided as argument
        name = None
        species = None

        if len(args) > 1 and not args[1].startswith("--"):
            name = args[1]

        # Interactive mode if name not provided
        if not name:
            print()
            print(f"    {Colors.BRIGHT_CYAN}🐾 Adopt a new pet!{Colors.RESET}")
            print()

            # Species selection
            print(f"    {Colors.BRIGHT_YELLOW}Choose a species:{Colors.RESET}")
            print()
            species_list = list_species()
            for i, sp in enumerate(species_list, 1):
                desc = _get_species_description(sp.name)
                print(f"    {Colors.GREEN}{i}.{Colors.RESET} {sp.emoji} {Colors.BOLD}{sp.display_name}{Colors.RESET}")
                print(f"       {Colors.DIM}{desc}{Colors.RESET}")
            print()

            species_choice = input(f"    {Colors.BRIGHT_YELLOW}Select (1-{len(species_list)}){Colors.RESET} {Colors.DIM}[1]{Colors.RESET}: ").strip()
            if species_choice.isdigit() and 1 <= int(species_choice) <= len(species_list):
                species = species_list[int(species_choice) - 1].name
            else:
                species = "cat"

            print()
            suggested = random.choice(NAMES)
            name = input(f"    {Colors.BRIGHT_YELLOW}Enter pet name{Colors.RESET} {Colors.DIM}[{suggested}]{Colors.RESET}: ").strip()
            if not name:
                name = suggested
        else:
            species = "cat"

        pet = create_new_pet(name, species=species)
        print("\n\n\n\n\n")  # Make room for animation
        animate_new_pet(pet.name)
        sp_config = pet.get_species_config()
        print(f"    {Colors.DIM}Your new {sp_config.emoji} {sp_config.display_name} needs care!{Colors.RESET}\n")
        display_pet(pet, animate=False)

    elif cmd == "list":
        show_pet_list()

    elif cmd == "switch":
        if len(args) < 2:
            print(f"\n    {Colors.YELLOW}Usage: pet switch <name or id>{Colors.RESET}")
            print(f"    {Colors.DIM}Use 'pet list' to see all pets.{Colors.RESET}\n")
            return

        identifier = args[1]
        success, pet_name = Pet.switch_to(identifier)

        if success:
            print(f"\n    {Colors.BRIGHT_GREEN}✓ Switched to {pet_name}{Colors.RESET}\n")
            pet = Pet.load()
            display_pet(pet)
        else:
            print(f"\n    {Colors.RED}Pet not found: {identifier}{Colors.RESET}")
            print(f"    {Colors.DIM}Use 'pet list' to see all pets.{Colors.RESET}\n")

    elif cmd == "rename":
        if len(args) < 2:
            print(f"\n    {Colors.YELLOW}Usage: pet rename <new-name>{Colors.RESET}\n")
            return

        pet = Pet.load()
        if not pet:
            print(f"\n    {Colors.YELLOW}You don't have a pet yet! Use 'pet new' first.{Colors.RESET}\n")
            return

        old_name = pet.name
        pet.name = args[1]
        pet.save()
        print(f"\n    {Colors.BRIGHT_GREEN}✓ Renamed {old_name} to {pet.name}{Colors.RESET}\n")

    elif cmd == "delete":
        if len(args) < 2:
            print(f"\n    {Colors.YELLOW}Usage: pet delete <name or id>{Colors.RESET}")
            print(f"    {Colors.DIM}Use 'pet list' to see all pets.{Colors.RESET}\n")
            return

        identifier = args[1]

        # Find the pet by name or ID
        pet_id, pet_data = get_pet_by_name(identifier)
        if not pet_id:
            pet_data = get_pet_by_id(identifier)
            if pet_data:
                pet_id = identifier

        if not pet_id or not pet_data:
            print(f"\n    {Colors.RED}Pet not found: {identifier}{Colors.RESET}")
            print(f"    {Colors.DIM}Use 'pet list' to see all pets.{Colors.RESET}\n")
            return

        pet_name = pet_data.get("name", "Unknown")

        # Check if --force flag is provided
        if "--force" not in args:
            print(f"\n    {Colors.BRIGHT_RED}⚠ Delete {pet_name}?{Colors.RESET}")
            print(f"    {Colors.DIM}This cannot be undone.{Colors.RESET}\n")
            confirm = input(f"    {Colors.YELLOW}Type 'yes' to confirm: {Colors.RESET}").strip().lower()
            if confirm != "yes":
                print(f"\n    {Colors.DIM}Cancelled.{Colors.RESET}\n")
                return

        delete_pet(pet_id)
        print(f"\n    {Colors.BRIGHT_GREEN}✓ Deleted {pet_name}{Colors.RESET}\n")

    elif cmd == "feed":
        pet = Pet.load()
        if not pet:
            print(f"\n    {Colors.YELLOW}You don't have a pet yet! Use 'pet new' first.{Colors.RESET}\n")
            return
        print()
        animate_eating()
        result = pet.feed()
        print(f"    {Colors.BRIGHT_GREEN}{result}{Colors.RESET}\n")
        display_pet(pet)

    elif cmd == "play":
        pet = Pet.load()
        if not pet:
            print(f"\n    {Colors.YELLOW}You don't have a pet yet! Use 'pet new' first.{Colors.RESET}\n")
            return
        print()
        animate_playing()
        result = pet.play()
        print(f"    {Colors.BRIGHT_MAGENTA}{result}{Colors.RESET}\n")
        display_pet(pet)

    elif cmd == "rest":
        pet = Pet.load()
        if not pet:
            print(f"\n    {Colors.YELLOW}You don't have a pet yet! Use 'pet new' first.{Colors.RESET}\n")
            return
        print()
        animate_sleeping()
        result = pet.rest()
        print(f"    {Colors.BRIGHT_CYAN}{result}{Colors.RESET}\n")
        display_pet(pet)

    elif cmd == "stats":
        pet = Pet.load()
        if not pet:
            print(f"\n    {Colors.YELLOW}You don't have a pet yet! Use 'pet new' first.{Colors.RESET}\n")
            return
        show_stats(pet)

    elif cmd == "status":
        # Machine-readable status for IDE integrations
        pet = Pet.load()

        json_output = "--json" in args

        if not pet:
            if json_output:
                print(json.dumps({"error": "no_pet", "message": "No pet exists"}))
            else:
                print(f"\n    {Colors.YELLOW}You don't have a pet yet! Use 'pet new' first.{Colors.RESET}\n")
            return

        pet.decay_stats()
        pet.save()

        if json_output:
            print(json.dumps(pet.to_status_dict()))
        else:
            display_pet(pet)

    elif cmd == "game":
        from .games import get_game, show_games_menu, GameResult

        if len(args) < 2:
            show_games_menu()
            return

        game_name = args[1].lower()
        pet = Pet.load()

        if not pet:
            print(f"\n    {Colors.YELLOW}You don't have a pet yet! Use 'pet new' first.{Colors.RESET}\n")
            return

        if not pet.alive:
            print(f"\n    {Colors.RED}Your pet is dead. Start a new one with: pet new{Colors.RESET}\n")
            return

        game = get_game(game_name)
        if not game:
            print(f"\n    {Colors.RED}Unknown game: {game_name}{Colors.RESET}")
            show_games_menu()
            return

        can_play, msg = game.can_play(pet)
        if not can_play:
            print(f"\n    {Colors.YELLOW}{msg}{Colors.RESET}\n")
            return

        outcome = game.play()
        game.apply_outcome(pet, outcome)

        # Show result
        print()
        if outcome.result == GameResult.WIN:
            print(f"    {Colors.BRIGHT_GREEN}🎉 {outcome.message}{Colors.RESET}")
            print(f"    {Colors.GREEN}+{outcome.happiness_delta} happiness{Colors.RESET}")
        elif outcome.result == GameResult.LOSE:
            print(f"    {Colors.BRIGHT_RED}😢 {outcome.message}{Colors.RESET}")
            if outcome.happiness_delta < 0:
                print(f"    {Colors.RED}{outcome.happiness_delta} happiness{Colors.RESET}")
        else:
            print(f"    {Colors.BRIGHT_YELLOW}🤝 {outcome.message}{Colors.RESET}")
            if outcome.happiness_delta > 0:
                print(f"    {Colors.GREEN}+{outcome.happiness_delta} happiness{Colors.RESET}")

        print(f"    {Colors.DIM}-{outcome.energy_cost} energy{Colors.RESET}")
        print()
        display_pet(pet)

    elif cmd == "graveyard":
        show_graveyard()

    elif cmd == "setup-hooks":
        setup_hooks()

    elif cmd == "commit":
        # Called by git hook
        pet = Pet.load()
        if pet and pet.alive:
            pet.on_commit()
            species = pet.get_species_config()
            hunger_gain = int(10 * species.commit_bonus)
            happiness_gain = int(5 * species.commit_bonus)
            print(f"    {Colors.BRIGHT_GREEN}🔨 *{pet.name} enjoyed your commit!* (+{hunger_gain} hunger, +{happiness_gain} happiness){Colors.RESET}")

    elif cmd == "test":
        # Wrapper to run tests and auto-detect pass/fail
        if len(args) < 2:
            print(f"\n    {Colors.YELLOW}Usage: pet test <command>{Colors.RESET}")
            print(f"    {Colors.DIM}Example: pet test pytest{Colors.RESET}")
            print(f"    {Colors.DIM}Example: pet test npm test{Colors.RESET}")
            print(f"    {Colors.DIM}Example: pet test go test ./...{Colors.RESET}\n")
            return

        test_cmd = args[1:]
        print(f"\n    {Colors.BRIGHT_CYAN}🧪 Running: {' '.join(test_cmd)}{Colors.RESET}\n")
        print(f"    {Colors.DIM}{'─' * 40}{Colors.RESET}\n")

        # Run the test command
        result = subprocess.run(test_cmd, shell=False)

        print(f"\n    {Colors.DIM}{'─' * 40}{Colors.RESET}")

        pet = Pet.load()
        if pet and pet.alive:
            species = pet.get_species_config()
            if result.returncode == 0:
                pet.on_test_pass()
                happiness_gain = int(15 * species.test_bonus)
                print()
                animate_test_pass()
                print(f"    {Colors.BRIGHT_GREEN}*{pet.name} celebrates!* (+{happiness_gain} happiness){Colors.RESET}\n")
            else:
                pet.on_test_fail()
                print()
                animate_test_fail()
                print(f"    {Colors.BRIGHT_RED}*{pet.name} looks disappointed* (-5 happiness){Colors.RESET}\n")

    elif cmd == "test-pass":
        # Manual: called after tests pass
        pet = Pet.load()
        if pet and pet.alive:
            pet.on_test_pass()
            species = pet.get_species_config()
            happiness_gain = int(15 * species.test_bonus)
            print(f"    {Colors.BRIGHT_GREEN}✅ *{pet.name} celebrates!* (+{happiness_gain} happiness){Colors.RESET}")

    elif cmd == "test-fail":
        # Manual: called after tests fail
        pet = Pet.load()
        if pet and pet.alive:
            pet.on_test_fail()
            print(f"    {Colors.BRIGHT_RED}❌ *{pet.name} looks disappointed* (-5 happiness){Colors.RESET}")

    elif cmd == "help":
        show_help()

    else:
        print(f"\n    {Colors.RED}Unknown command: {cmd}{Colors.RESET}")
        print(f"    {Colors.DIM}Use 'pet help' for available commands.{Colors.RESET}\n")


def _get_species_description(species: str) -> str:
    """Get a short description for a species."""
    descriptions = {
        "cat": "Balanced stats, loves naps (+30% rest bonus)",
        "dog": "Energetic, needs attention (+50% play bonus)",
        "dragon": "Hungry, rewards code (+50% commit/test bonus)",
        "robot": "Efficient, loves tests (+50% rest/test bonus)",
    }
    return descriptions.get(species, "A mysterious creature")


if __name__ == "__main__":
    main()
