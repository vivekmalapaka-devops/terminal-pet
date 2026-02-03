# Terminal Pet 🐾

A tamagotchi that lives in your terminal. Feed it with git commits. Play with it by running tests. Win mini-games. Don't let it die.

```
    ╭─────────────────────────────╮
    │    🐾 Terminal Pet 🐾        │
    ╰─────────────────────────────╯

       /\_/\
      ( ^.^ )
       > ^ <
      /|   |\

    Pixel 🐣 (baby 🐱)
    Age: 3 days

    🍖 Hunger:    ████████████████░░░░ 80%
    💜 Happiness: ██████████████████░░ 92%
    ⚡ Energy:    ████████████░░░░░░░░ 60%

    *purrs contentedly*
```

## Features

- **Multiple Pets** - Adopt and switch between different pets
- **4 Species** - Cat, Dog, Dragon, Robot - each with unique traits
- **Mini-Games** - Number guessing, rock-paper-scissors, tic-tac-toe, hangman
- **VS Code Extension** - See your pet's status in the status bar
- **Git Integration** - Auto-feed on commits
- **Test Integration** - Happiness based on test results

## Installation

### Option 1: pipx (Recommended)

```bash
pipx install git+https://github.com/vivekmalapaka-devops/terminal-pet.git
```

### Option 2: pip

```bash
pip install git+https://github.com/vivekmalapaka-devops/terminal-pet.git
```

### Option 3: Local install

```bash
git clone https://github.com/vivekmalapaka-devops/terminal-pet.git
cd terminal-pet
pip install -e .
```

## Usage

```bash
# Show your pet
pet

# Adopt a new pet (choose species)
pet new
pet new Pixel    # with custom name

# Care for your pet
pet feed         # Feed your pet 🍖
pet play         # Play with your pet 🎮
pet rest         # Let your pet rest 😴

# Pet management
pet list         # Show all your pets
pet switch Byte  # Switch to another pet
pet rename Max   # Rename current pet
pet stats        # Detailed statistics
pet graveyard    # Visit dead pets 🪦

# Mini-games
pet game         # Show available games
pet game guess   # Number guessing (1-10)
pet game rps     # Rock-paper-scissors
pet game ttt     # Tic-tac-toe
pet game hangman # Hangman (coding words)

# Integrations
pet setup-hooks  # Auto-feed on git commits
pet test pytest  # Run tests & update happiness
pet status --json  # JSON output for IDE plugins
```

## Species

Choose your pet's species when adopting:

| Species | Emoji | Traits |
|---------|-------|--------|
| **Cat** | 🐱 | Balanced stats, +30% rest bonus |
| **Dog** | 🐕 | Energetic, +50% play bonus, needs more attention |
| **Dragon** | 🐉 | Hungry, +50% commit/test bonus |
| **Robot** | 🤖 | Efficient, +50% rest/test bonus |

Each species has unique ASCII art, messages, and stat behaviors.

## Mini-Games

Win games to boost happiness, lose and your pet feels down.

| Game | Command | Energy | Win Bonus |
|------|---------|--------|-----------|
| Number Guessing | `pet game guess` | 5 | +15 happiness |
| Rock-Paper-Scissors | `pet game rps` | 5 | +15 happiness |
| Tic-Tac-Toe | `pet game ttt` | 10 | +20 happiness |
| Hangman | `pet game hangman` | 10 | +20 happiness |

## VS Code / Windsurf Extension

See your pet's status in the editor status bar.

### Installation

```bash
cd vscode-extension
npm install
npm run compile
npx vsce package --allow-missing-repository
```

Then in VS Code/Windsurf:
1. `Cmd+Shift+P` → "Install from VSIX"
2. Select `terminal-pet-1.0.0.vsix`

### Features

- Status bar shows pet name and mood emoji
- Hover for detailed stats
- Click to open pet in terminal
- Warning indicators when stats are low

## How It Works

### Stats

Your pet has three stats that decay over time:

| Stat | Base Decay | How to Restore |
|------|------------|----------------|
| 🍖 Hunger | -2/hour | Feed, git commits |
| 💜 Happiness | -1.5/hour | Play, passing tests, win games |
| ⚡ Energy | -1/hour | Rest |

**Decay rates vary by species!**

**If hunger or happiness reach 0, your pet dies!**

### Evolution

Your pet evolves based on age:

| Stage | Age |
|-------|-----|
| 🥚 Egg | Day 0 |
| 🐣 Baby | Day 1+ |
| 🐱 Teen | Day 7+ |
| 🦁 Adult | Day 30+ |

### Git Integration

Auto-feed on every commit:

```bash
pet setup-hooks
```

Rewards vary by species (dragons get +50% bonus).

To remove:
```bash
git config --global --unset core.hooksPath
```

### Test Integration

Wrap your test commands:

```bash
pet test pytest
pet test npm test
pet test go test ./...
```

- ✅ Tests pass: +15 happiness (more for dragons/robots)
- ❌ Tests fail: -5 happiness

## Data Storage

Pet data is stored in `~/.terminal-pet/`:
- `pets.json` - All pets and active pet
- `graveyard.json` - Record of dead pets

## Tips

- Commit often to keep your pet fed
- Write tests and make them pass
- Play mini-games for happiness boosts
- Choose species based on your workflow:
  - **Cat** - Casual coding
  - **Dog** - Lots of play breaks
  - **Dragon** - Heavy committer, test-driven
  - **Robot** - CI/CD focused

## License

MIT
