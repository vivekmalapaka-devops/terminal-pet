"""Animation functions for Terminal Pet."""

import random
import sys
import time

from .constants import Colors

# Animation particles
SPARKLES = ["✨", "⭐", "🌟", "💫", "⚡"]
HEARTS = ["💖", "💗", "💓", "💕", "❤️"]
PARTICLES = ["·", "•", "°", "✦", "✧"]


def clear_lines(n):
    """Clear n lines above cursor."""
    for _ in range(n):
        sys.stdout.write('\033[A')  # Move up
        sys.stdout.write('\033[K')  # Clear line


def animate_typing(text, delay=0.03):
    """Type out text with animation."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def animate_pet_entrance(art, color, delay=0.05):
    """Animate pet appearing line by line."""
    for line in art:
        print(f"    {color}{line}{Colors.RESET}")
        sys.stdout.flush()
        time.sleep(delay)


def animate_eating():
    """Show eating animation."""
    frames = [
        "🍖 nom...",
        "🍖 nom nom...",
        "🍖 nom nom nom...",
        "😋 *burp*",
    ]
    for frame in frames:
        sys.stdout.write(f"\r    {Colors.BRIGHT_GREEN}{frame}{Colors.RESET}              ")
        sys.stdout.flush()
        time.sleep(0.4)
    print()


def animate_playing():
    """Show playing animation."""
    frames = [
        "🎮 *bounces*    ",
        "🎮   *jumps*    ",
        "🎮     *spins*  ",
        "🎮 *rolls around*",
        "😄 *happy!*     ",
    ]
    for frame in frames:
        sys.stdout.write(f"\r    {Colors.BRIGHT_MAGENTA}{frame}{Colors.RESET}         ")
        sys.stdout.flush()
        time.sleep(0.3)
    print()


def animate_sleeping():
    """Show sleeping animation."""
    frames = ["😴 z", "😴 zZ", "😴 zZz", "😴 zZzZ", "😴 zZzZz"]
    for frame in frames:
        sys.stdout.write(f"\r    {Colors.BRIGHT_CYAN}{frame}{Colors.RESET}         ")
        sys.stdout.flush()
        time.sleep(0.3)
    print()


def animate_test_pass():
    """Celebrate passing tests."""
    frames = ["🎉", "🎉✨", "🎉✨🌟", "🎉✨🌟⭐", "✅ Tests passed!"]
    for frame in frames:
        sys.stdout.write(f"\r    {Colors.BRIGHT_GREEN}{frame}{Colors.RESET}              ")
        sys.stdout.flush()
        time.sleep(0.2)
    print()


def animate_test_fail():
    """Show disappointment for failing tests."""
    frames = ["💔", "💔...", "💔......", "❌ Tests failed"]
    for frame in frames:
        sys.stdout.write(f"\r    {Colors.BRIGHT_RED}{frame}{Colors.RESET}              ")
        sys.stdout.flush()
        time.sleep(0.3)
    print()


def get_random_particle():
    """Get a random decorative particle."""
    return random.choice(PARTICLES)


def animate_sparkle(duration=0.5):
    """Show a quick sparkle animation."""
    frames = 5
    delay = duration / frames
    for _ in range(frames):
        sparkle = random.choice(SPARKLES)
        sys.stdout.write(f"\r    {sparkle} ")
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write("\r      \r")


def animate_new_pet(name):
    """Animate new pet adoption."""
    print()
    print(f"    {Colors.BRIGHT_CYAN}✨ Adopting a new pet...{Colors.RESET}")
    sys.stdout.flush()
    time.sleep(0.5)

    # Egg hatching animation
    frames = [
        ["    ___    ", "   /   \\   ", "  |     |  ", "  |     |  ", "   \\___/   ", "           "],
        ["    ___    ", "   / · \\   ", "  |     |  ", "  |     |  ", "   \\___/   ", "   crack!  "],
        ["    ___    ", "   /···\\   ", "  | · · |  ", "  |  o  |  ", "   \\___/   ", "  CRACK!!  "],
        ["   \\   /   ", "    |||    ", "   /   \\   ", "  ( o.o )  ", "   > ^ <   ", "   hello!  "],
        ["           ", "   /\\_/\\   ", "  ( ^.^ )  ", "   > ^ <   ", "  /|   |\\  ", "           "],
    ]

    # Print initial empty lines for animation space
    for _ in range(7):
        print()

    for i, frame in enumerate(frames):
        # Move cursor up
        sys.stdout.write(f"\033[7A")
        sys.stdout.flush()

        for line in frame:
            print(f"    {Colors.BRIGHT_YELLOW}{line}{Colors.RESET}          ")
        print()
        sys.stdout.flush()
        time.sleep(0.6)  # Slower animation

    print(f"    {Colors.BRIGHT_GREEN}🎉 Welcome, {name}! 🎉{Colors.RESET}")
    print()
