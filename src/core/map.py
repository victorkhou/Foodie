class Map:
    """
    Represents a 3D navigable space with defined boundaries.
    
    The coordinate system uses:
    - X-axis: East (+) / West (-)
    - Y-axis: North (+) / South (-)
    - Z-axis: Up (+) / Down (-)
    - Origin: (0, 0, 0) represents the minimum corner of the map
    """
    
    def __init__(self, width: float, height: float, depth: float):
        """
        Initialize a Map with specified dimensions.
        
        Args:
            width: Maximum x-coordinate (east-west dimension)
            height: Maximum y-coordinate (north-south dimension)
            depth: Maximum z-coordinate (vertical dimension)
        """
        self.width = width
        self.height = height
        self.depth = depth
        self.min_x = 0
        self.min_y = 0
        self.min_z = 0
    
    def is_valid_position(self, x: float, y: float, z: float) -> bool:
        """
        Check if a given coordinate position is within valid map boundaries.
        
        Args:
            x: X-coordinate to validate
            y: Y-coordinate to validate
            z: Z-coordinate to validate
            
        Returns:
            True if the position is within boundaries, False otherwise
        """
        return (self.min_x <= x <= self.width and
                self.min_y <= y <= self.height and
                self.min_z <= z <= self.depth)
    
    def get_boundaries(self) -> dict:
        """
        Get the minimum and maximum values for each axis.
        
        Returns:
            Dictionary containing min/max values for x, y, and z axes
        """
        return {
            'min_x': self.min_x,
            'max_x': self.width,
            'min_y': self.min_y,
            'max_y': self.height,
            'min_z': self.min_z,
            'max_z': self.depth
        }
