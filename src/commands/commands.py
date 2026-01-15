"""
Command library for VTest.

This module provides an extensible command system for handling user input.
"""

from typing import Callable, Dict, List, Type
from src.core.player import Player
from src.core.map import Map
from src import config

# Import movement command classes from move module
from src.commands.move import LookCommand, MoveCommand


# =============================================================================
# COMMAND REGISTRY - Overview of all available commands
# =============================================================================
# Add new commands here to make them available in the game
# All command metadata is defined here in one place

AVAILABLE_COMMANDS = [
    # System Commands
    {
        "class": "QuitCommand",
        "name": "quit",
        "aliases": ["q"],
        "description": "Exit the game",
    },
    {
        "class": "LookCommand",
        "name": "look",
        "aliases": ["l"],
        "description": "Show current position and minimap",
    },
    # Movement Commands
    {
        "class": "MoveCommand",
        "name": "north",
        "aliases": ["n"],
        "description": "Move north",
        "move_func": "move_north",
    },
    {
        "class": "MoveCommand",
        "name": "south",
        "aliases": ["s"],
        "description": "Move south",
        "move_func": "move_south",
    },
    {
        "class": "MoveCommand",
        "name": "east",
        "aliases": ["e"],
        "description": "Move east",
        "move_func": "move_east",
    },
    {
        "class": "MoveCommand",
        "name": "west",
        "aliases": ["w"],
        "description": "Move west",
        "move_func": "move_west",
    },
]

# =============================================================================
# COMMAND IMPLEMENTATIONS
# =============================================================================


class Command:
    """Base class for game commands."""
    
    def __init__(self, name: str, aliases: List[str], description: str):
        """
        Initialize a command.
        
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
        Execute the command.
        
        Args:
            player: The player object
            game_map: The game map object
            
        Returns:
            True if the game should continue, False to exit
        """
        raise NotImplementedError("Subclasses must implement execute()")
    
    def matches(self, input_str: str) -> bool:
        """Check if the input matches this command."""
        return input_str.lower() in [self.name.lower()] + [a.lower() for a in self.aliases]


class QuitCommand(Command):
    """Command to exit the game."""
    
    def __init__(self, name: str, aliases: List[str], description: str):
        """
        Initialize the quit command.
        
        Args:
            name: Primary name of the command
            aliases: List of alternative names/shortcuts
            description: Description of what the command does
        """
        super().__init__(name, aliases, description)
    
    def execute(self, player: Player, game_map: Map) -> bool:
        print("\nExiting game. Goodbye!")
        return False


class CommandRegistry:
    """Registry for managing game commands."""
    
    def __init__(self):
        """Initialize the command registry with default commands."""
        self.commands: List[Command] = []
        self._register_default_commands()
    
    def _register_default_commands(self):
        """Register the default set of commands from AVAILABLE_COMMANDS."""
        # Map class names to actual classes
        command_classes = {
            "QuitCommand": QuitCommand,
            "LookCommand": LookCommand,
            "MoveCommand": MoveCommand,
        }
        
        for cmd_config in AVAILABLE_COMMANDS:
            class_name = cmd_config["class"]
            if class_name in command_classes:
                command_class = command_classes[class_name]
                
                # Create instance with config parameters
                if class_name == "MoveCommand":
                    # MoveCommand needs additional move_func parameter
                    instance = command_class(
                        name=cmd_config["name"],
                        aliases=cmd_config["aliases"],
                        description=cmd_config["description"],
                        move_func=cmd_config["move_func"]
                    )
                else:
                    # Other commands just need name, aliases, description
                    instance = command_class(
                        name=cmd_config["name"],
                        aliases=cmd_config["aliases"],
                        description=cmd_config["description"]
                    )
                
                self.register(instance)
    
    def register(self, command: Command):
        """
        Register a new command.
        
        Args:
            command: The command to register
        """
        self.commands.append(command)
    
    def find_command(self, input_str: str) -> Command:
        """
        Find a command matching the input string.
        
        Args:
            input_str: The user input string
            
        Returns:
            The matching command, or None if not found
        """
        for command in self.commands:
            if command.matches(input_str):
                return command
        return None
    
    def get_help_text(self) -> str:
        """
        Generate help text listing all available commands.
        
        Returns:
            Formatted help text string
        """
        lines = []
        for command in self.commands:
            aliases_str = ", ".join([command.name] + command.aliases)
            lines.append(f"  {aliases_str}: {command.description}")
        return "\n".join(lines)
    
    def get_command_list(self) -> str:
        """
        Get a compact list of all commands with aliases.
        
        Returns:
            Formatted command list string
        """
        parts = []
        for command in self.commands:
            if command.aliases:
                parts.append(f"{command.name}/{'/'.join(command.aliases)}")
            else:
                parts.append(command.name)
        return ", ".join(parts)
