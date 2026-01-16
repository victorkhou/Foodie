#!/usr/bin/env python3
"""
VTest - Interactive game loop for the Player-Map Navigation System.

This script provides the main game loop with an extensible command system
that supports both exact and partial command matching. Players can navigate
a 3D grid-based map using directional commands.

Features:
- Partial command matching (e.g., "qu" matches "quit")
- ASCII minimap visualization
- Configurable world dimensions and starting position
- Extensible command registry
"""

from src.core.map import Map
from src.core.player import Player
from src.commands.commands import CommandRegistry
from src.commands.move import print_minimap
from src import config


def print_map_info(game_map: Map):
    """
    Display map boundary information.
    
    Args:
        game_map: The game map object
    """
    boundaries = game_map.get_boundaries()
    print(f"Map boundaries: X[{boundaries['min_x']}-{boundaries['max_x']}], "
          f"Y[{boundaries['min_y']}-{boundaries['max_y']}], "
          f"Z[{boundaries['min_z']}-{boundaries['max_z']}]")


def main():
    """
    Main game loop.
    
    Initializes the game world, player, and command registry, then enters
    the main input loop where commands are processed until the player quits.
    """
    print("=" * 60)
    print("VTest - Player-Map Navigation System")
    print("=" * 60)
    
    # Create a map using config dimensions
    game_map = Map(width=config.WORLD_WIDTH, height=config.WORLD_HEIGHT, depth=config.WORLD_DEPTH)
    print_map_info(game_map)
    
    # Create a player at configured starting position
    player = Player(x=config.PLAYER_START_X, y=config.PLAYER_START_Y, z=config.PLAYER_START_Z, game_map=game_map)
    
    # Initialize command registry
    command_registry = CommandRegistry()
    
    print(f"\nCommands: {command_registry.get_command_list()}")
    print("=" * 60)
    
    # Show initial position and minimap
    print_minimap(player, game_map)
    
    # Game loop
    while True:
        user_input = input("\nEnter command: ").strip()
        
        if not user_input:
            continue
        
        command = command_registry.find_command(user_input)
        
        if command:
            # Execute command and check if game should continue
            if not command.execute(player, game_map):
                break
        else:
            print(f"Invalid command: '{user_input}'")
            print(f"Available commands: {command_registry.get_command_list()}")


if __name__ == "__main__":
    main()
