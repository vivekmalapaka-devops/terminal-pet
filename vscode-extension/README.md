# Terminal Pet - VS Code Extension

Shows your terminal pet's status in VS Code's status bar.

## Features

- **Status Bar Integration**: See your pet's name and mood emoji at a glance
- **Hover Details**: View detailed stats by hovering over the status bar item
- **Warning Indicators**: Get notified when your pet's stats are low
- **Quick Actions**: Click to interact with your pet in the terminal

## Requirements

- [Terminal Pet](https://github.com/yourname/terminal-pet) must be installed
- Python 3.8 or higher

## Installation

### From Source

1. Clone this repository
2. Run `npm install` in the `vscode-extension` directory
3. Run `npm run compile`
4. Press F5 in VS Code to launch the extension in development mode

### Manual Installation

1. Build the extension: `npm run compile`
2. Package it: `npx vsce package`
3. Install the `.vsix` file in VS Code

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| `terminal-pet.pollInterval` | `60000` | How often to check pet status (ms) |
| `terminal-pet.showInStatusBar` | `true` | Show pet in status bar |
| `terminal-pet.pythonPath` | `python3` | Path to Python interpreter |

## Commands

- **Terminal Pet: Show Pet** - Open terminal and show pet
- **Terminal Pet: Feed Pet** - Feed your pet
- **Terminal Pet: Play with Pet** - Play with your pet
- **Terminal Pet: Let Pet Rest** - Let your pet rest
- **Terminal Pet: Refresh Status** - Manually refresh status

## Status Bar Icons

- 😊 Happy - Your pet is doing great!
- 😐 Normal - Pet is okay
- 😢 Sad - Pet needs attention
- 😋 Hungry - Feed your pet!
- 😴 Sleeping - Pet is tired
- ⚠️ Warning - Stats are getting low
- 💀 Dead - Your pet has died

## Development

```bash
# Install dependencies
npm install

# Compile TypeScript
npm run compile

# Watch mode
npm run watch

# Run extension
# Press F5 in VS Code
```

## License

MIT
