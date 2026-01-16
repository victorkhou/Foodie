# VTest Project Structure

This document describes the organization of the VTest codebase.

## Directory Layout

```
VTest/
├── main.py                   # Entry point - run this to start the game
├── README.md                 # Project documentation
├── STRUCTURE.md              # This file
│
├── src/                      # All source code
│   ├── __init__.py
│   ├── config.py            # Configuration settings (world, player, minimap)
│   ├── game.py              # Game loop implementation
│   │
│   ├── core/                # Core game components
│   │   ├── __init__.py
│   │   ├── map.py          # Map class with boundary validation
│   │   └── player.py       # Player class with movement logic
│   │
│   └── commands/            # Command system
│       ├── __init__.py
│       ├── commands.py     # Command registry and base classes
│       └── move.py         # Movement and minimap commands
│
├── tests/                   # Test suite
│   ├── __init__.py
│   ├── test_map.py         # Map unit tests (8 tests)
│   ├── test_player.py      # Player unit tests (17 tests)
│   └── test_integration.py # Integration tests (3 tests)
│
└── .kiro/                   # Kiro IDE configuration
    └── specs/               # Feature specifications
        └── player-map-navigation/
            ├── requirements.md  # Feature requirements (EARS format)
            ├── design.md        # Design document
            └── tasks.md         # Implementation tasks
```

## Module Descriptions

### Top Level

- **main.py**: Entry point to start the game
  - Imports and runs the main game loop
  - Run with: `python main.py`

### src/ - All Source Code

Root directory for all Python source code.

- **config.py**: Single source of truth for all configurable settings
  - World dimensions (width, height, depth)
  - Player starting position (x, y, z)
  - Minimap settings (radius, characters, borders)

- **game.py**: Game loop implementation
  - User input handling
  - Command processing
  - Game state management

### src/core/ - Core Game Components

Contains the fundamental game logic classes:

- **map.py**: Map class
  - Defines navigable space boundaries
  - Validates position coordinates
  - Provides boundary information

- **player.py**: Player class
  - Maintains player position (x, y, z)
  - Implements movement methods (north, south, east, west)
  - Validates movements against map boundaries

### src/commands/ - Command System

Extensible command architecture with partial matching support:

- **commands.py**: Command infrastructure
  - `AVAILABLE_COMMANDS`: Registry of all commands (single source of truth)
  - `Command`: Base class for all commands
  - `QuitCommand`: System command to exit
  - `CommandRegistry`: Command management with exact and partial matching
    - Exact matching: Full command names and aliases
    - Partial matching: Commands starting with input (alphabetically sorted)
    - Dynamic class lookup via `globals()` eliminates manual mapping

- **move.py**: Movement-specific commands
  - `print_minimap()`: ASCII minimap visualization
  - `LookCommand`: Display position and minimap
  - `MoveCommand`: Generic movement command class

### tests/ - Test Suite

Comprehensive test coverage (28 tests total):

- **test_map.py**: Map class unit tests
  - Initialization tests
  - Boundary validation tests
  - Edge case tests

- **test_player.py**: Player class unit tests
  - Initialization tests
  - Movement tests
  - Boundary collision tests

- **test_integration.py**: Integration tests
  - Multi-move sequences
  - Boundary interaction
  - Perimeter navigation

Run tests with:
```bash
python tests/test_map.py
python tests/test_player.py
python tests/test_integration.py
```

### .kiro/specs/ - Feature Specifications

Spec-driven development artifacts:

- **requirements.md**: EARS-formatted requirements with user stories
- **design.md**: Detailed design document with architecture and interfaces
- **tasks.md**: Implementation task list with completion tracking

## Import Structure

The project uses relative imports from the root directory:

```python
# From main.py
from src.game import main

# From src/game.py
from src.core.map import Map
from src.core.player import Player
from src.commands.commands import CommandRegistry
from src.commands.move import print_minimap
from src import config

# From src/commands/commands.py
from src.core.player import Player
from src.core.map import Map
from src.commands.move import LookCommand, MoveCommand
from src import config

# From tests/
import sys
sys.path.insert(0, '..')
from src.core.map import Map
from src.core.player import Player
```

## Adding New Features

### Adding a New Command

The command system uses dynamic class lookup, requiring only one definition:

1. Create command class (inherit from `Command` base class)
2. Add command definition to `AVAILABLE_COMMANDS` in `src/commands/commands.py`
3. Command is automatically registered and available with:
   - Exact matching (full command name)
   - Alias matching (shortcuts)
   - Partial matching (first few letters)

Example:
```python
# In AVAILABLE_COMMANDS:
{
    "class": "InventoryCommand",
    "name": "inventory",
    "aliases": ["inv", "i"],
    "description": "Show player inventory",
    # Additional parameters passed to constructor as kwargs
}
```

The `CommandRegistry` uses `globals()` to dynamically look up command classes by name, eliminating the need for manual class mapping.

### Adding New Core Functionality

1. Add new class to `src/core/` directory
2. Create corresponding tests in `tests/`
3. Update imports in dependent modules
4. Update documentation

### Modifying Configuration

Edit `src/config.py` to change:
- World size
- Starting position
- Minimap appearance
- Display characters

No code changes required - configuration is loaded at runtime.

## Design Principles

1. **Separation of Concerns**: Clear boundaries between game logic, commands, and UI
2. **Extensibility**: Easy to add new commands and features
3. **Configuration**: Centralized settings for easy customization
4. **Testability**: Comprehensive test coverage for core functionality
5. **Modularity**: Logical grouping of related functionality
6. **User-Friendly Input**: Partial command matching for faster gameplay

## Command Matching System

The command system supports three types of matching:

1. **Exact Match**: Full command name (e.g., "quit")
2. **Alias Match**: Shortcut aliases (e.g., "q" for "quit")
3. **Partial Match**: Beginning of command name (e.g., "qu" for "quit")

When multiple commands could match a partial input, the system selects the first match alphabetically. For example:
- "e" → "east" (not "exit" if both existed)
- "s" → "south" (alias match takes precedence)
- "so" → "south" (partial match)

## Version History

- **v1.0**: Initial implementation with core navigation
- **v2.0**: Added command system and minimap
- **v3.0**: Reorganized into modular structure (current)
