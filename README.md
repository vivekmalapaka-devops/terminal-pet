# Terminal Pet 🐾

A tamagotchi that lives in your terminal. Feed it with git commits. Play with it by running tests. Don't let it die.

```
    ╭─────────────────────────────╮
    │    🐾 Terminal Pet 🐾        │
    ╰─────────────────────────────╯

       /\_/\
      ( ^.^ )
       > ^ <
      /|   |\

    Pixel 🐣 (baby)
    Age: 3 days

    🍖 Hunger:    ████████████████░░░░ 80%
    💜 Happiness: ██████████████████░░ 92%
    ⚡ Energy:    ████████████░░░░░░░░ 60%

    *purrs contentedly*
```

## Installation

### Option 1: pipx (Recommended)

```bash
pipx install git+https://github.com/vivekmalapaka-devops/terminal-pet.git
```

This automatically makes the `pet` command available globally.

### Option 2: pip

```bash
pip install git+https://github.com/vivekmalapaka-devops/terminal-pet.git
```

After installing, add Python's bin directory to your PATH:

**macOS/Linux (zsh):**
```bash
echo 'export PATH="/Library/Frameworks/Python.framework/Versions/3.13/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

**macOS/Linux (bash):**
```bash
echo 'export PATH="/Library/Frameworks/Python.framework/Versions/3.13/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

> Note: Your Python path may differ. Run `python3 -c "import sysconfig; print(sysconfig.get_path('scripts'))"` to find it.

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

# Adopt a new pet
pet new
pet new Pixel    # with custom name

# Care for your pet
pet feed         # Feed your pet 🍖
pet play         # Play with your pet 🎮
pet rest         # Let your pet rest 😴

# View stats
pet stats        # Detailed statistics
pet graveyard    # Visit dead pets 🪦

# Integrations
pet setup-hooks  # Auto-feed on git commits
pet test pytest  # Run tests & update happiness
```

**Alternative:** If `pet` isn't in your PATH, you can also use `python3 -m terminalpet`.

## How It Works

### Stats

Your pet has three main stats that decay over time:

| Stat | Decay Rate | How to Restore |
|------|------------|----------------|
| 🍖 Hunger | -2/hour | Feed, git commits |
| 💜 Happiness | -1.5/hour | Play, passing tests |
| ⚡ Energy | -1/hour | Rest |

**If hunger or happiness reach 0, your pet dies!**

### Evolution

Your pet evolves based on age:

| Stage | Age | Appearance |
|-------|-----|------------|
| 🥚 Egg | Day 0 | Just hatched |
| 🐣 Baby | Day 1+ | Small and cute |
| 🐱 Teen | Day 7+ | Growing up |
| 🦁 Adult | Day 30+ | Fully grown |

### Git Integration

Set up automatic feeding on every commit:

```bash
pet setup-hooks
```

This installs a global git hook that feeds your pet (+10 hunger, +5 happiness) every time you commit.

To remove:
```bash
git config --global --unset core.hooksPath
```

### Test Integration

Wrap your test commands to affect your pet's happiness:

```bash
pet test pytest
pet test npm test
pet test go test ./...
```

- ✅ Tests pass: +15 happiness
- ❌ Tests fail: -5 happiness

## Data Storage

Pet data is stored in `~/.terminal-pet/`:
- `pet.json` - Current pet state
- `graveyard.json` - Record of dead pets

## Tips

- Commit often to keep your pet fed
- Write tests and make them pass to keep your pet happy
- Don't forget to let your pet rest when energy is low
- Check on your pet daily - stats decay even when you're away

## License

MIT
