# VTest

A 3D player-map navigation system with an extensible command-based interface.

## Overview

VTest is an interactive text-based game that allows players to navigate through a 3D map space. The system features boundary detection, a visual minimap, and an extensible command system for easy feature additions.

## Features

- **3D Navigation**: Move through a configurable 3D world with X, Y, and Z coordinates
- **Boundary Detection**: Automatic collision detection at map boundaries
- **ASCII Minimap**: Visual representation of the player's surroundings
- **Extensible Commands**: Easy-to-extend command system for adding new features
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

- `north` or `n` - Move north (increase Y coordinate)
- `south` or `s` - Move south (decrease Y coordinate)
- `east` or `e` - Move east (increase X coordinate)
- `west` or `w` - Move west (decrease X coordinate)
- `look` or `l` - Display current position and minimap
- `quit` or `q` - Exit the game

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

1. Add command definition to `AVAILABLE_COMMANDS` in `src/commands/commands.py`
2. Create command class in appropriate module (or create new module)
3. Register class in `CommandRegistry._register_default_commands()`

Example:
```python
{
    "class": "MyCommand",
    "name": "mycommand",
    "aliases": ["mc"],
    "description": "Does something cool",
}
```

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