"""
Command library for VTest.

This module provides an extensible command system for handling user input.
Commands support both exact matching and partial matching - if a user enters
a partial command (e.g., "qu"), the system will match it to the first command
alphabetically that starts with that input (e.g., "quit").

To add a new command:
1. Create a command class that inherits from Command
2. Add it to AVAILABLE_COMMANDS with all required parameters
3. The command will be automatically registered via globals() lookup
"""

from typing import List
from src.core.player import Player
from src.core.map import Map

# Import movement command classes from move module
from src.commands.move import LookCommand, MoveCommand


# =============================================================================
# COMMAND REGISTRY
# =============================================================================
# Add new commands here to make them available in the game.
# All command metadata is defined in one place.
#
# The 'class' field is automatically looked up via globals(), so ensure
# the command class is imported or defined in this module.
#
# Required fields for all commands:
#   - class: Name of the command class (string)
#   - name: Primary command name
#   - aliases: List of shortcuts/alternative names
#   - description: What the command does
#
# Additional fields are passed as kwargs to the command class constructor.
# =============================================================================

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
    """
    Base class for game commands.
    
    All commands must inherit from this class and implement the execute() method.
    Commands support exact and partial matching via the matches() method.
    """
    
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
        """
        Check if the input exactly matches this command's name or aliases.
        
        Args:
            input_str: User input string
            
        Returns:
            True if input matches name or any alias (case-insensitive)
        """
        return input_str.lower() in [self.name.lower()] + [a.lower() for a in self.aliases]


class QuitCommand(Command):
    """Command to exit the game."""
    
    def execute(self, player: Player, game_map: Map) -> bool:
        """Exit the game."""
        print("\nExiting game. Goodbye!")
        return False


class CommandRegistry:
    """
    Registry for managing and executing game commands.
    
    The registry automatically loads commands from AVAILABLE_COMMANDS and
    supports both exact and partial command matching. When a partial match
    is used (e.g., "qu" for "quit"), the first matching command in
    alphabetical order is selected.
    """
    
    def __init__(self):
        """Initialize the command registry and register default commands."""
        self.commands: List[Command] = []
        self._register_default_commands()
    
    def _register_default_commands(self):
        """
        Register the default set of commands from AVAILABLE_COMMANDS.
        
        Uses globals() to dynamically look up command classes by name,
        eliminating the need for manual class mapping.
        """
        for cmd_config in AVAILABLE_COMMANDS:
            class_name = cmd_config["class"]
            
            # Dynamically look up the command class by name
            command_class = globals().get(class_name)
            
            if command_class:
                # Build kwargs from config, excluding 'class' key
                kwargs = {k: v for k, v in cmd_config.items() if k != "class"}
                
                # Create instance with all config parameters
                instance = command_class(**kwargs)
                self.register(instance)
    
    def register(self, command: Command):
        """
        Register a new command.
        
        Args:
            command: The command instance to register
        """
        self.commands.append(command)
    
    def find_command(self, input_str: str) -> Command:
        """
        Find a command matching the input string.
        
        Matching strategy:
        1. First tries exact matching against command names and aliases
        2. If no exact match, tries partial matching (commands that start with input)
        3. Returns the first partial match in alphabetical order
        
        Args:
            input_str: The user input string
            
        Returns:
            The matching Command object, or None if not found
            
        Examples:
            >>> registry.find_command("quit")  # Exact match
            <QuitCommand>
            >>> registry.find_command("q")     # Alias match
            <QuitCommand>
            >>> registry.find_command("qu")    # Partial match
            <QuitCommand>
        """
        input_lower = input_str.lower()
        
        # First, try exact matching
        for command in self.commands:
            if command.matches(input_str):
                return command
        
        # If no exact match, try partial matching
        # Collect all commands whose name or aliases start with the input
        partial_matches = []
        for command in self.commands:
            # Check if command name starts with input
            if command.name.lower().startswith(input_lower):
                partial_matches.append((command.name.lower(), command))
            else:
                # Check if any alias starts with input
                for alias in command.aliases:
                    if alias.lower().startswith(input_lower):
                        partial_matches.append((alias.lower(), command))
                        break
        
        # Return the first match in alphabetical order
        if partial_matches:
            partial_matches.sort(key=lambda x: x[0])
            return partial_matches[0][1]
        
        return None
    
    def get_help_text(self) -> str:
        """
        Generate help text listing all available commands.
        
        Returns:
            Formatted help text string with command names, aliases, and descriptions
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
            Formatted command list string (e.g., "quit/q, look/l, north/n")
        """
        parts = []
        for command in self.commands:
            if command.aliases:
                parts.append(f"{command.name}/{'/'.join(command.aliases)}")
            else:
                parts.append(command.name)
        return ", ".join(parts)
