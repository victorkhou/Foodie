"""
Movement and minimap functionality for VTest.

This module contains commands related to player movement and map visualization.
All movement commands inherit from the base Command class pattern and support
both exact and partial command matching.
"""

from typing import List
from src.core.player import Player
from src.core.map import Map
from src import config


# =============================================================================
# MINIMAP UTILITIES
# =============================================================================

def print_minimap(player: Player, game_map: Map):
    """
    Display an ASCII minimap showing the player and surrounding positions.
    
    The minimap shows a grid centered on the player's current position,
    with different characters representing the player, valid spaces, and
    out-of-bounds areas. The size is controlled by config.MINIMAP_RADIUS.
    
    Args:
        player: The player object
        game_map: The game map object
    """
    x, y, z = player.get_position()
    
    print(f"\nCurrent position: ({x}, {y}, {z})")
    
    # Calculate grid size based on config
    grid_size = config.MINIMAP_RADIUS * 2 + 1
    cell_width = len(config.MINIMAP_PLAYER_CHAR) + len(config.MINIMAP_CELL_PADDING) * 2
    border_width = grid_size * cell_width + 2
    
    print(f"\nMinimap ({grid_size}x{grid_size} area):")
    print("  " + config.MINIMAP_BORDER_HORIZONTAL * border_width)
    
    # Display from north to south (y from high to low)
    for dy in range(config.MINIMAP_RADIUS, -config.MINIMAP_RADIUS - 1, -1):
        row = "  " + config.MINIMAP_BORDER_VERTICAL
        for dx in range(-config.MINIMAP_RADIUS, config.MINIMAP_RADIUS + 1):
            check_x = x + dx
            check_y = y + dy
            
            # Check if position is within map boundaries
            if game_map.is_valid_position(check_x, check_y, z):
                if dx == 0 and dy == 0:
                    char = config.MINIMAP_PLAYER_CHAR
                else:
                    char = config.MINIMAP_VALID_CHAR
            else:
                char = config.MINIMAP_BOUNDARY_CHAR
            
            row += config.MINIMAP_CELL_PADDING + char + config.MINIMAP_CELL_PADDING
        row += config.MINIMAP_BORDER_VERTICAL
        print(row)
    
    print("  " + config.MINIMAP_BORDER_HORIZONTAL * border_width)
    print(f"  Legend: {config.MINIMAP_PLAYER_CHAR} = You, "
          f"{config.MINIMAP_VALID_CHAR} = Valid space, "
          f"{config.MINIMAP_BOUNDARY_CHAR} = Out of bounds")


# =============================================================================
# MOVEMENT COMMAND CLASSES
# =============================================================================

class LookCommand:
    """
    Command to display current position and minimap.
    
    This command shows the player's current coordinates and renders
    an ASCII minimap of the surrounding area.
    """
    
    def __init__(self, name: str, aliases: List[str], description: str):
        """
        Initialize the look command.
        
        Args:
            name: Primary name of the command
            aliases: List of alternative names/shortcuts
            description: Description of what the command does
        """
        self.name = name
        self.aliases = aliases
        self.description = description
    
    def execute(self, player: Player, game_map: Map) -> bool:
        """
        Display the minimap.
        
        Args:
            player: The player object
            game_map: The game map object
            
        Returns:
            True to continue the game
        """
        print_minimap(player, game_map)
        return True
    
    def matches(self, input_str: str) -> bool:
        """
        Check if the input exactly matches this command's name or aliases.
        
        Args:
            input_str: User input string
            
        Returns:
            True if input matches name or any alias (case-insensitive)
        """
        return input_str.lower() in [self.name.lower()] + [a.lower() for a in self.aliases]


class MoveCommand:
    """
    Command for directional movement (north, south, east, west).
    
    This class handles all directional movement by dynamically calling
    the appropriate movement method on the player object based on the
    move_func parameter.
    """
    
    def __init__(self, name: str, aliases: List[str], description: str, move_func: str):
        """
        Initialize a movement command.
        
        Args:
            name: Primary name of the command (e.g., "north")
            aliases: List of alternative names/shortcuts (e.g., ["n"])
            description: Description of what the command does
            move_func: Name of the player method to call for movement (e.g., "move_north")
        """
        self.name = name
        self.aliases = aliases
        self.description = description
        self.move_func = move_func
    
    def execute(self, player: Player, game_map: Map) -> bool:
        """
        Execute the movement command.
        
        Attempts to move the player in the specified direction and displays
        the result. Shows the updated minimap on successful movement.
        
        Args:
            player: The player object
            game_map: The game map object
            
        Returns:
            True to continue the game
        """
        move_method = getattr(player, self.move_func)
        if move_method():
            print(f"✓ Moved {self.name}")
            print_minimap(player, game_map)
        else:
            print(f"✗ Cannot move {self.name} - boundary reached")
        return True
    
    def matches(self, input_str: str) -> bool:
        """
        Check if the input exactly matches this command's name or aliases.
        
        Args:
            input_str: User input string
            
        Returns:
            True if input matches name or any alias (case-insensitive)
        """
        return input_str.lower() in [self.name.lower()] + [a.lower() for a in self.aliases]
