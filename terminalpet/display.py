"""Display and UI functions for Terminal Pet."""

from datetime import datetime

from .constants import Colors, MOOD_COLORS, STAGE_EMOJIS
from .storage import GRAVEYARD_FILE, load_graveyard, list_all_pets
from .animations import animate_pet_entrance


def get_stat_bar(value, width=20):
    """Generate a colored stat bar."""
    filled = int((value / 100) * width)
    empty = width - filled

    if value > 60:
        color = Colors.BRIGHT_GREEN
    elif value > 30:
        color = Colors.BRIGHT_YELLOW
    else:
        color = Colors.BRIGHT_RED

    return f"{color}{'█' * filled}{Colors.DIM}{'░' * empty}{Colors.RESET} {value:.0f}%"


def print_header():
    """Print a fancy header."""
    header = f"""
    {Colors.BRIGHT_CYAN}╭─────────────────────────────╮
    │    {Colors.BRIGHT_MAGENTA}🐾 Terminal Pet 🐾{Colors.BRIGHT_CYAN}        │
    ╰─────────────────────────────╯{Colors.RESET}
    """
    print(header)


def display_pet(pet, animate=True):
    """Display the pet with stats."""
    pet.decay_stats()
    evolution_msg = pet.update_stage()
    pet.save()

    mood = pet.get_mood()
    color = MOOD_COLORS.get(mood, Colors.BRIGHT_CYAN)
    species = pet.get_species_config()

    # Header
    print_header()

    # ASCII art with animation
    art = pet.get_ascii_art()
    if animate:
        animate_pet_entrance(art, color, delay=0.04)
    else:
        for line in art:
            print(f"    {color}{line}{Colors.RESET}")

    print()

    # Name, species and stage with decorations
    stage_emoji = species.stage_emojis.get(pet.stage, STAGE_EMOJIS.get(pet.stage, ""))
    print(f"    {Colors.BOLD}{color}{pet.name}{Colors.RESET} {stage_emoji} {Colors.DIM}({pet.stage} {species.emoji}){Colors.RESET}")
    print(f"    {Colors.DIM}Age: {pet.get_age_days()} days{Colors.RESET}")
    print()

    if pet.alive:
        # Stat bars with labels
        print(f"    {Colors.YELLOW}🍖 Hunger:{Colors.RESET}    {get_stat_bar(pet.hunger)}")
        print(f"    {Colors.MAGENTA}💜 Happiness:{Colors.RESET} {get_stat_bar(pet.happiness)}")
        print(f"    {Colors.CYAN}⚡ Energy:{Colors.RESET}    {get_stat_bar(pet.energy)}")
        print()

        # Message with mood color
        message = pet.get_message()
        print(f"    {color}{Colors.DIM}{message}{Colors.RESET}")
    else:
        print(f"    {Colors.RED}💀 Status: DEAD{Colors.RESET}")
        print()
        print(f"    {Colors.DIM}You let your pet die.{Colors.RESET}")
        print(f"    {Colors.DIM}Use 'pet new' to adopt a new one.{Colors.RESET}")

    if evolution_msg:
        print()
        print(f"    {Colors.BRIGHT_YELLOW}✨ {evolution_msg} ✨{Colors.RESET}")

    # Footer decoration
    print()
    print(f"    {Colors.DIM}{'─' * 30}{Colors.RESET}")
    print()


def show_stats(pet):
    """Show detailed stats."""
    mood = pet.get_mood()
    color = MOOD_COLORS.get(mood, Colors.BRIGHT_CYAN)
    species = pet.get_species_config()

    print()
    print(f"    {Colors.BRIGHT_CYAN}╭─────────────────────────────╮")
    print(f"    │  {Colors.BOLD}📊 {pet.name}'s Stats{Colors.RESET}{Colors.BRIGHT_CYAN}         │")
    print(f"    ╰─────────────────────────────╯{Colors.RESET}")
    print()
    print(f"    {Colors.DIM}Species:{Colors.RESET}      {species.emoji} {Colors.BOLD}{species.display_name}{Colors.RESET}")
    print(f"    {Colors.DIM}Age:{Colors.RESET}          {Colors.BOLD}{pet.get_age_days()}{Colors.RESET} days")
    print(f"    {Colors.DIM}Stage:{Colors.RESET}        {color}{pet.stage}{Colors.RESET}")
    print(f"    {Colors.DIM}Status:{Colors.RESET}       {Colors.GREEN if pet.alive else Colors.RED}{'Alive ✓' if pet.alive else 'Dead ✗'}{Colors.RESET}")
    print()
    print(f"    {Colors.BRIGHT_YELLOW}─── Activity ───{Colors.RESET}")
    print(f"    {Colors.DIM}🔨 Commits fed:{Colors.RESET}  {Colors.BOLD}{pet.commits}{Colors.RESET}")
    print(f"    {Colors.DIM}✅ Tests passed:{Colors.RESET} {Colors.GREEN}{pet.tests_passed}{Colors.RESET}")
    print(f"    {Colors.DIM}❌ Tests failed:{Colors.RESET} {Colors.RED}{pet.tests_failed}{Colors.RESET}")
    print(f"    {Colors.DIM}🍖 Times fed:{Colors.RESET}    {pet.times_fed}")
    print(f"    {Colors.DIM}🎮 Times played:{Colors.RESET} {pet.times_played}")
    print()


def show_pet_list():
    """Show list of all pets."""
    pets = list_all_pets()

    if not pets:
        print(f"\n    {Colors.DIM}No pets yet. Use 'pet new' to adopt one!{Colors.RESET}\n")
        return

    print()
    print(f"    {Colors.BRIGHT_CYAN}╭─────────────────────────────╮")
    print(f"    │       {Colors.BRIGHT_MAGENTA}🐾 Your Pets 🐾{Colors.BRIGHT_CYAN}        │")
    print(f"    ╰─────────────────────────────╯{Colors.RESET}")
    print()

    for pet_id, pet_data, is_active in pets:
        name = pet_data.get("name", "Unknown")
        species = pet_data.get("species", "cat")
        alive = pet_data.get("alive", True)
        stage = pet_data.get("stage", "egg")

        # Get species emoji
        from .species import get_species
        sp = get_species(species)

        # Status indicators
        active_marker = f"{Colors.BRIGHT_GREEN}► {Colors.RESET}" if is_active else "  "
        status = f"{Colors.GREEN}●{Colors.RESET}" if alive else f"{Colors.RED}✗{Colors.RESET}"

        print(f"    {active_marker}{status} {sp.emoji} {Colors.BOLD}{name}{Colors.RESET} {Colors.DIM}({stage}){Colors.RESET}")
        print(f"       {Colors.DIM}ID: {pet_id}{Colors.RESET}")

    print()
    print(f"    {Colors.DIM}Use 'pet switch <name>' to change active pet{Colors.RESET}")
    print()


def show_graveyard():
    """Show the graveyard of dead pets."""
    graveyard = load_graveyard()

    if not graveyard:
        print(f"\n    {Colors.DIM}The graveyard is empty. Keep your pet alive!{Colors.RESET}\n")
        return

    print()
    print(f"    {Colors.DIM}╭─────────────────────────────╮")
    print(f"    │       {Colors.RED}🪦 Pet Graveyard 🪦{Colors.DIM}     │")
    print(f"    ╰─────────────────────────────╯{Colors.RESET}")
    print()

    for i, dead_pet in enumerate(graveyard, 1):
        died = datetime.fromisoformat(dead_pet["died"])
        cause_emoji = "🍽️" if dead_pet['cause'] == 'starvation' else "💔"
        species = dead_pet.get('species', 'cat')

        # Get species emoji
        from .species import get_species
        sp = get_species(species)

        print(f"    {Colors.DIM}┌───────────────────────┐{Colors.RESET}")
        print(f"    {Colors.DIM}│{Colors.RESET} {sp.emoji} {Colors.RED}{dead_pet['name']}{Colors.RESET} {Colors.DIM}({dead_pet['stage']}){Colors.RESET}")
        print(f"    {Colors.DIM}│ Lived: {dead_pet['age_days']} days{Colors.RESET}")
        print(f"    {Colors.DIM}│ Died: {died.strftime('%Y-%m-%d')}{Colors.RESET}")
        print(f"    {Colors.DIM}│ Cause: {cause_emoji} {dead_pet['cause']}{Colors.RESET}")
        print(f"    {Colors.DIM}│ Commits: {dead_pet['commits']}{Colors.RESET}")
        print(f"    {Colors.DIM}└───────────────────────┘{Colors.RESET}")
        print()


def show_help():
    """Show help information."""
    print(f"""
    {Colors.BRIGHT_CYAN}╭─────────────────────────────────────╮
    │     {Colors.BRIGHT_MAGENTA}🐾 Terminal Pet Help 🐾{Colors.BRIGHT_CYAN}          │
    ╰─────────────────────────────────────╯{Colors.RESET}

    {Colors.BRIGHT_YELLOW}Basic Commands:{Colors.RESET}
      {Colors.GREEN}pet{Colors.RESET}              Show your pet
      {Colors.GREEN}pet new [name]{Colors.RESET}   Adopt a new pet
      {Colors.GREEN}pet feed{Colors.RESET}         Feed your pet 🍖
      {Colors.GREEN}pet play{Colors.RESET}         Play with your pet 🎮
      {Colors.GREEN}pet rest{Colors.RESET}         Let your pet rest 😴

    {Colors.BRIGHT_YELLOW}Pet Management:{Colors.RESET}
      {Colors.GREEN}pet list{Colors.RESET}         Show all your pets
      {Colors.GREEN}pet switch <name>{Colors.RESET} Switch to another pet
      {Colors.GREEN}pet rename <name>{Colors.RESET} Rename current pet
      {Colors.GREEN}pet delete <name>{Colors.RESET} Delete a pet
      {Colors.GREEN}pet stats{Colors.RESET}        Show detailed stats 📊
      {Colors.GREEN}pet graveyard{Colors.RESET}    Visit dead pets 🪦

    {Colors.BRIGHT_YELLOW}Mini-Games:{Colors.RESET}
      {Colors.GREEN}pet game{Colors.RESET}         Show available games
      {Colors.GREEN}pet game guess{Colors.RESET}   Number guessing game
      {Colors.GREEN}pet game rps{Colors.RESET}     Rock-paper-scissors
      {Colors.GREEN}pet game ttt{Colors.RESET}     Tic-tac-toe
      {Colors.GREEN}pet game hangman{Colors.RESET} Hangman (coding words)

    {Colors.BRIGHT_YELLOW}Integrations:{Colors.RESET}
      {Colors.GREEN}pet setup-hooks{Colors.RESET}  Auto-feed on git commits 🔧
      {Colors.GREEN}pet test <cmd>{Colors.RESET}   Run tests & update happiness 🧪
      {Colors.GREEN}pet status --json{Colors.RESET} JSON output for IDE plugins

    {Colors.BRIGHT_YELLOW}Your pet needs:{Colors.RESET}
      {Colors.YELLOW}🍖 Hunger:{Colors.RESET}    Feed it or make git commits
      {Colors.MAGENTA}💜 Happiness:{Colors.RESET} Play with it, pass tests, or win games
      {Colors.CYAN}⚡ Energy:{Colors.RESET}    Let it rest

    {Colors.RED}If hunger or happiness reach 0, your pet dies!{Colors.RESET}
    """)
