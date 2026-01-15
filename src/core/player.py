class Player:
    """
    Represents a player object with 3D coordinates that can navigate within a map.
    
    The player maintains position state and validates movements against map boundaries.
    """
    
    def __init__(self, x: float, y: float, z: float, game_map):
        """
        Initialize a Player with specified coordinates and map reference.
        
        Args:
            x: Initial x-coordinate (east-west axis)
            y: Initial y-coordinate (north-south axis)
            z: Initial z-coordinate (vertical axis)
            game_map: Reference to the Map object for boundary validation
            
        Raises:
            ValueError: If game_map is None or if initial position is outside map boundaries
        """
        if game_map is None:
            raise ValueError("Player requires a valid Map object reference")
        
        if not game_map.is_valid_position(x, y, z):
            raise ValueError(f"Initial position ({x}, {y}, {z}) is outside map boundaries")
        
        self.x = x
        self.y = y
        self.z = z
        self.map = game_map
    
    def get_position(self) -> tuple[float, float, float]:
        """
        Get the current position of the player.
        
        Returns:
            Tuple containing (x, y, z) coordinates
        """
        return (self.x, self.y, self.z)
    
    def move_north(self) -> bool:
        """
        Attempt to move the player north (increase y coordinate by 1).
        
        Returns:
            True if movement succeeds, False if blocked by boundary
        """
        new_y = self.y + 1
        if self.map.is_valid_position(self.x, new_y, self.z):
            self.y = new_y
            return True
        return False
    
    def move_south(self) -> bool:
        """
        Attempt to move the player south (decrease y coordinate by 1).
        
        Returns:
            True if movement succeeds, False if blocked by boundary
        """
        new_y = self.y - 1
        if self.map.is_valid_position(self.x, new_y, self.z):
            self.y = new_y
            return True
        return False
    
    def move_east(self) -> bool:
        """
        Attempt to move the player east (increase x coordinate by 1).
        
        Returns:
            True if movement succeeds, False if blocked by boundary
        """
        new_x = self.x + 1
        if self.map.is_valid_position(new_x, self.y, self.z):
            self.x = new_x
            return True
        return False
    
    def move_west(self) -> bool:
        """
        Attempt to move the player west (decrease x coordinate by 1).
        
        Returns:
            True if movement succeeds, False if blocked by boundary
        """
        new_x = self.x - 1
        if self.map.is_valid_position(new_x, self.y, self.z):
            self.x = new_x
            return True
        return False
