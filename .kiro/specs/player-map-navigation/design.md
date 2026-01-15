# Design Document

## Overview

VTest implements a 3D coordinate-based navigation system with an extensible command architecture. The system consists of core game components (Player and Map classes), a flexible command system with registry pattern, and a configuration-driven approach for easy customization. The design emphasizes separation of concerns, extensibility, and maintainability.

## Architecture

The system follows a modular architecture with clear separation:

### Source Code (`src/`)
All Python source code is organized under the `src/` directory:

#### Core Components (`src/core/`)
- **Player Class**: Manages player state (coordinates) and movement operations
- **Map Class**: Manages map boundaries and position validation

#### Command System (`src/commands/`)
- **Command Registry**: Central registry for all available commands
- **Command Classes**: Modular command implementations (movement, system commands)
- **Move Module**: Movement-specific commands and minimap visualization

#### Configuration (`src/config.py`)
- Single source of truth for all configurable settings
- World dimensions, player starting position, minimap settings

#### Game Loop (`src/game.py`)
- Main game loop and user interaction
- Command processing and game state management

### Entry Point (`main.py`)
- Top-level entry point that launches the game
- Run with: `python main.py`

### Tests (`tests/`)
- Comprehensive test suite for all components
- Unit tests and integration tests

## Components and Interfaces

### Player Class (`src/core/player.py`)

```python
class Player:
    def __init__(self, x: float, y: float, z: float, game_map: Map)
    def move_north(self) -> bool
    def move_south(self) -> bool
    def move_east(self) -> bool
    def move_west(self) -> bool
    def get_position(self) -> tuple[float, float, float]
```

**Attributes:**
- `x`: Current x-coordinate (east-west axis)
- `y`: Current y-coordinate (north-south axis)
- `z`: Current z-coordinate (vertical axis)
- `map`: Reference to the Map object for boundary validation

**Methods:**
- `move_north()`: Attempts to move north (increase y), returns True if successful
- `move_south()`: Attempts to move south (decrease y), returns True if successful
- `move_east()`: Attempts to move east (increase x), returns True if successful
- `move_west()`: Attempts to move west (decrease x), returns True if successful
- `get_position()`: Returns current (x, y, z) coordinates as a tuple

### Map Class (`src/core/map.py`)

```python
class Map:
    def __init__(self, width: float, height: float, depth: float)
    def is_valid_position(self, x: float, y: float, z: float) -> bool
    def get_boundaries(self) -> dict
```

**Attributes:**
- `width`: Maximum x-coordinate (east-west dimension)
- `height`: Maximum y-coordinate (north-south dimension)
- `depth`: Maximum z-coordinate (vertical dimension)
- `min_x`, `min_y`, `min_z`: Minimum coordinates (default to 0)

**Methods:**
- `is_valid_position(x, y, z)`: Returns True if the position is within map boundaries
- `get_boundaries()`: Returns dictionary with min/max values for each axis

### Command System (`src/commands/`)

#### Command Registry (`src/commands/commands.py`)

```python
AVAILABLE_COMMANDS = [
    {
        "class": "CommandClass",
        "name": "command_name",
        "aliases": ["alias1", "alias2"],
        "description": "Command description",
        # Additional parameters as needed
    }
]

class CommandRegistry:
    def __init__(self)
    def register(self, command: Command)
    def find_command(self, input_str: str) -> Command
    def get_help_text(self) -> str
    def get_command_list(self) -> str
```

**Design Pattern**: Registry pattern for command management
- All commands defined in `AVAILABLE_COMMANDS` list
- Single source of truth for command metadata
- Dynamic command instantiation based on configuration

#### Movement Commands (`src/commands/move.py`)

```python
def print_minimap(player: Player, game_map: Map)

class LookCommand:
    def __init__(self, name: str, aliases: List[str], description: str)
    def execute(self, player: Player, game_map: Map) -> bool
    def matches(self, input_str: str) -> bool

class MoveCommand:
    def __init__(self, name: str, aliases: List[str], description: str, move_func: str)
    def execute(self, player: Player, game_map: Map) -> bool
    def matches(self, input_str: str) -> bool
```

**Features:**
- ASCII minimap visualization with configurable radius
- Automatic minimap display after movement
- Boundary indicators (player, valid space, out of bounds)

### Configuration (`src/config.py`)

```python
# World Configuration
WORLD_WIDTH = 10
WORLD_HEIGHT = 10
WORLD_DEPTH = 10

# Player Configuration
PLAYER_START_X = 5
PLAYER_START_Y = 5
PLAYER_START_Z = 5

# Minimap Configuration
MINIMAP_RADIUS = 2
MINIMAP_PLAYER_CHAR = "**"
MINIMAP_VALID_CHAR = ".."
MINIMAP_BOUNDARY_CHAR = "##"
# ... additional minimap settings
```

## Data Models

### Coordinate System

- **X-axis**: East (+) / West (-)
- **Y-axis**: North (+) / South (-)
- **Z-axis**: Up (+) / Down (-)
- **Origin**: (0, 0, 0) represents the minimum corner of the map
- **Movement Step**: Each directional command moves the player by 1 unit in the corresponding direction

### Movement Logic

1. Player receives a directional command (north/south/east/west)
2. Command system routes input to appropriate MoveCommand instance
3. MoveCommand calls corresponding player movement method
4. Player calculates new position based on current position + movement delta
5. Player validates new position against map boundaries using `Map.is_valid_position()`
6. If valid, update player coordinates, display minimap, and return True
7. If invalid, maintain current position, show error message, and return False

### Command Processing Flow

1. User enters command string
2. CommandRegistry.find_command() matches input to registered command
3. Command.execute() is called with player and map references
4. Command performs its action and returns continue/exit flag
5. Game loop continues or exits based on return value

## Error Handling

- **Boundary Violations**: When a movement would place the player outside map boundaries, the movement is rejected and the player remains at the current position. The movement method returns False and displays an error message.
- **Invalid Map Reference**: If Player is initialized without a valid Map object, raise a ValueError during initialization.
- **Invalid Coordinates**: If initial coordinates are outside map boundaries during Player initialization, raise a ValueError.
- **Unknown Commands**: If user enters an unrecognized command, display error message with list of available commands.

## Extensibility

### Adding New Commands

1. Define command in `AVAILABLE_COMMANDS` list in `commands/commands.py`
2. Create command class implementing required interface (name, aliases, description, execute, matches)
3. Register class in `CommandRegistry._register_default_commands()`
4. Command automatically available in game

### Customization Points

- **World Size**: Modify `WORLD_WIDTH`, `WORLD_HEIGHT`, `WORLD_DEPTH` in `src/config.py`
- **Starting Position**: Modify `PLAYER_START_X/Y/Z` in `src/config.py`
- **Minimap Appearance**: Modify `MINIMAP_*` settings in `src/config.py`
- **New Movement Types**: Add new methods to Player class and corresponding commands
- **New Command Categories**: Create new modules in `src/commands/` directory

## Testing Strategy

### Unit Tests (`tests/`)

**Player Class Tests (`test_player.py`):**
- Test initialization with valid coordinates
- Test initialization with invalid coordinates (outside map boundaries)
- Test each directional movement within boundaries
- Test boundary rejection for each direction
- Test get_position() returns correct coordinates
- Test multiple movements in sequence

**Map Class Tests (`test_map.py`):**
- Test initialization with various dimensions
- Test is_valid_position() with positions inside boundaries
- Test is_valid_position() with positions outside boundaries
- Test is_valid_position() on exact boundaries
- Test get_boundaries() returns correct values

### Integration Tests (`test_integration.py`)

- Test player movement sequence (multiple moves in different directions)
- Test player reaching and bouncing off boundaries
- Test player navigation around the entire map perimeter

### Test Coverage

- 28 total tests (8 map + 17 player + 3 integration)
- All core functionality covered
- Boundary conditions tested
- Integration scenarios validated
