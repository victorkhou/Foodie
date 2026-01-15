"""
Configuration file for the Player-Map Navigation System.

This module contains all configurable settings for the game.
Modify these values to customize the game behavior and appearance.
"""


# =============================================================================
# WORLD CONFIGURATION
# =============================================================================

# World dimensions (x, y, z coordinates)
WORLD_WIDTH = 10   # Maximum x-coordinate (east-west dimension)
WORLD_HEIGHT = 10  # Maximum y-coordinate (north-south dimension)
WORLD_DEPTH = 10   # Maximum z-coordinate (vertical dimension)


# =============================================================================
# PLAYER CONFIGURATION
# =============================================================================

# Player starting position (x, y, z)
PLAYER_START_X = 5
PLAYER_START_Y = 5
PLAYER_START_Z = 5


# =============================================================================
# MINIMAP CONFIGURATION
# =============================================================================

# Minimap boundary size (number of positions to show in each direction)
# A value of 2 shows 2 positions in each direction (5x5 grid total)
MINIMAP_RADIUS = 2

# ASCII characters for minimap display
MINIMAP_PLAYER_CHAR = "**"      # Character representing the player
MINIMAP_VALID_CHAR = ".."       # Character representing valid/walkable space
MINIMAP_BOUNDARY_CHAR = "##"    # Character representing out-of-bounds areas

# Minimap border characters
MINIMAP_BORDER_HORIZONTAL = "-"
MINIMAP_BORDER_VERTICAL = "|"

# Minimap spacing
MINIMAP_CELL_PADDING = " "      # Padding around each cell character
