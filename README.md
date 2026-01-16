# VTest

A 3D player-map navigation system with an extensible command-based interface.

## Overview

VTest is an interactive text-based game that allows players to navigate through a 3D map space. The system features boundary detection, a visual minimap, and an extensible command system for easy feature additions.

## Features

- **3D Navigation**: Move through a configurable 3D world with X, Y, and Z coordinates
- **Boundary Detection**: Automatic collision detection at map boundaries
- **ASCII Minimap**: Visual representation of the player's surroundings
- **Extensible Commands**: Easy-to-extend command system for adding new features
- **Partial Command Matching**: Type partial commands (e.g., "qu" for "quit") for faster input
- **Configurable**: Centralized configuration for world size, player position, and display settings

## Project Structure

```
VTest/
├── main.py                # Main entry point - run this to start the game
├── README.md              # Project documentation
├── STRUCTURE.md           # Detailed structure guide
│
├── src/                   # All source code
│   ├── config.py         # Configuration settings
│   ├── game.py           # Game loop implementation
│   │
│   ├── core/             # Core game components
│   │   ├── map.py       # Map class with boundary validation
│   │   └── player.py    # Player class with movement logic
│   │
│   └── commands/         # Command system
│       ├── commands.py  # Command registry and base classes
│       └── move.py      # Movement and minimap commands
│
├── tests/                # Test suite
│   ├── test_map.py      # Map unit tests
│   ├── test_player.py   # Player unit tests
│   └── test_integration.py # Integration tests
│
└── .kiro/specs/         # Feature specifications
    └── player-map-navigation/
        ├── requirements.md
        ├── design.md
        └── tasks.md
```

## Installation

No external dependencies required! VTest runs on Python 3.10+.

```bash
# Clone the repository
git clone <repository-url>
cd VTest

# Run the game
python main.py
```

## Usage

### Running the Game

```bash
python main.py
```

### Available Commands

Commands support both exact matching and partial matching. You can type the full command name, an alias, or just the beginning of a command name.

**Full Commands:**
- `north` or `n` - Move north (increase Y coordinate)
- `south` or `s` - Move south (decrease Y coordinate)
- `east` or `e` - Move east (increase X coordinate)
- `west` or `w` - Move west (decrease X coordinate)
- `look` or `l` - Display current position and minimap
- `quit` or `q` - Exit the game

**Partial Matching Examples:**
- `qu` → matches `quit`
- `lo` → matches `look`
- `no` → matches `north`
- `ea` → matches `east`

When multiple commands could match a partial input, the first command alphabetically is selected.

### Configuration

Edit `src/config.py` to customize:

- **World dimensions**: `WORLD_WIDTH`, `WORLD_HEIGHT`, `WORLD_DEPTH`
- **Starting position**: `PLAYER_START_X`, `PLAYER_START_Y`, `PLAYER_START_Z`
- **Minimap settings**: `MINIMAP_RADIUS`, character symbols, borders
- **Display characters**: Player, valid space, and boundary markers

## Running Tests

```bash
# Run all tests
python tests/test_map.py
python tests/test_player.py
python tests/test_integration.py
```

All tests should pass with 28 total tests (8 map + 17 player + 3 integration).

## Adding New Commands

The command system uses dynamic class lookup via `globals()`, so you only need to define commands in one place:

1. Create your command class (inheriting from `Command` base class)
2. Add command definition to `AVAILABLE_COMMANDS` in `src/commands/commands.py`
3. The command is automatically registered and available

Example:
```python
# In AVAILABLE_COMMANDS list:
{
    "class": "MyCommand",
    "name": "mycommand",
    "aliases": ["mc"],
    "description": "Does something cool",
    # Any additional parameters are passed to the constructor
}
```

Commands automatically support:
- Exact matching (full command name)
- Alias matching (shortcuts)
- Partial matching (first few letters)

## Development

### Architecture

- **src/core/**: Core game logic (Map, Player)
- **src/commands/**: Command system with registry pattern
- **src/config.py**: Single source of truth for configuration
- **src/game.py**: Main game loop and user interaction
- **main.py**: Entry point that launches the game

### Design Principles

- **Separation of Concerns**: Clear boundaries between game logic, commands, and UI
- **Extensibility**: Easy to add new commands and features
- **Configuration**: Centralized settings for easy customization
- **Testability**: Comprehensive test coverage for core functionality

## License

MIT License

## Contributing

Contributions welcome! Please ensure all tests pass before submitting pull requests.