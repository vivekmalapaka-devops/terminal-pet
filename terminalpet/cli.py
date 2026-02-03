#!/usr/bin/env python3
"""CLI entry point for Terminal Pet."""

import random
import subprocess
import sys

from .constants import Colors, NAMES
from .pet import Pet, create_new_pet
from .display import display_pet, show_stats, show_graveyard, show_help
from .animations import (
    animate_eating,
    animate_playing,
    animate_sleeping,
    animate_test_pass,
    animate_test_fail,
    animate_new_pet,
)
from .hooks import setup_hooks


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
        if len(args) > 1:
            name = args[1]
        else:
            # Interactive name input
            print()
            print(f"    {Colors.BRIGHT_CYAN}🐾 Adopt a new pet!{Colors.RESET}")
            print()
            suggested = random.choice(NAMES)
            name = input(f"    {Colors.BRIGHT_YELLOW}Enter pet name{Colors.RESET} {Colors.DIM}[{suggested}]{Colors.RESET}: ").strip()
            if not name:
                name = suggested

        pet = create_new_pet(name)
        print("\n\n\n\n\n")  # Make room for animation
        animate_new_pet(pet.name)
        print(f"    {Colors.DIM}Take good care of your new friend.{Colors.RESET}\n")
        display_pet(pet, animate=False)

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

    elif cmd == "graveyard":
        show_graveyard()

    elif cmd == "setup-hooks":
        setup_hooks()

    elif cmd == "commit":
        # Called by git hook
        pet = Pet.load()
        if pet and pet.alive:
            pet.on_commit()
            print(f"    {Colors.BRIGHT_GREEN}🔨 *{pet.name} enjoyed your commit!* (+10 hunger, +5 happiness){Colors.RESET}")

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
            if result.returncode == 0:
                pet.on_test_pass()
                print()
                animate_test_pass()
                print(f"    {Colors.BRIGHT_GREEN}*{pet.name} celebrates!* (+15 happiness){Colors.RESET}\n")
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
            print(f"    {Colors.BRIGHT_GREEN}✅ *{pet.name} celebrates!* (+15 happiness){Colors.RESET}")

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


if __name__ == "__main__":
    main()
