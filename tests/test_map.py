import unittest
import sys
sys.path.insert(0, '..')
from src.core.map import Map


class TestMap(unittest.TestCase):
    """Unit tests for the Map class."""
    
    def test_initialization_standard_dimensions(self):
        """Test Map initialization with standard dimensions."""
        game_map = Map(10, 10, 10)
        self.assertEqual(game_map.width, 10)
        self.assertEqual(game_map.height, 10)
        self.assertEqual(game_map.depth, 10)
        self.assertEqual(game_map.min_x, 0)
        self.assertEqual(game_map.min_y, 0)
        self.assertEqual(game_map.min_z, 0)
    
    def test_initialization_different_dimensions(self):
        """Test Map initialization with different dimensions."""
        game_map = Map(20, 15, 5)
        self.assertEqual(game_map.width, 20)
        self.assertEqual(game_map.height, 15)
        self.assertEqual(game_map.depth, 5)
    
    def test_initialization_small_dimensions(self):
        """Test Map initialization with small dimensions."""
        game_map = Map(1, 1, 1)
        self.assertEqual(game_map.width, 1)
        self.assertEqual(game_map.height, 1)
        self.assertEqual(game_map.depth, 1)
    
    def test_is_valid_position_inside_boundaries(self):
        """Test is_valid_position with positions inside boundaries."""
        game_map = Map(10, 10, 10)
        self.assertTrue(game_map.is_valid_position(5, 5, 5))
        self.assertTrue(game_map.is_valid_position(0, 0, 0))
        self.assertTrue(game_map.is_valid_position(10, 10, 10))
    
    def test_is_valid_position_on_boundaries(self):
        """Test is_valid_position with positions exactly on boundaries."""
        game_map = Map(10, 10, 10)
        self.assertTrue(game_map.is_valid_position(0, 5, 5))
        self.assertTrue(game_map.is_valid_position(10, 5, 5))
        self.assertTrue(game_map.is_valid_position(5, 0, 5))
        self.assertTrue(game_map.is_valid_position(5, 10, 5))
        self.assertTrue(game_map.is_valid_position(5, 5, 0))
        self.assertTrue(game_map.is_valid_position(5, 5, 10))
    
    def test_is_valid_position_outside_boundaries(self):
        """Test is_valid_position with positions outside boundaries."""
        game_map = Map(10, 10, 10)
        self.assertFalse(game_map.is_valid_position(-1, 5, 5))
        self.assertFalse(game_map.is_valid_position(11, 5, 5))
        self.assertFalse(game_map.is_valid_position(5, -1, 5))
        self.assertFalse(game_map.is_valid_position(5, 11, 5))
        self.assertFalse(game_map.is_valid_position(5, 5, -1))
        self.assertFalse(game_map.is_valid_position(5, 5, 11))
    
    def test_get_boundaries(self):
        """Test get_boundaries returns correct values."""
        game_map = Map(10, 10, 10)
        boundaries = game_map.get_boundaries()
        self.assertEqual(boundaries['min_x'], 0)
        self.assertEqual(boundaries['max_x'], 10)
        self.assertEqual(boundaries['min_y'], 0)
        self.assertEqual(boundaries['max_y'], 10)
        self.assertEqual(boundaries['min_z'], 0)
        self.assertEqual(boundaries['max_z'], 10)
    
    def test_get_boundaries_different_dimensions(self):
        """Test get_boundaries with different map dimensions."""
        game_map = Map(20, 15, 5)
        boundaries = game_map.get_boundaries()
        self.assertEqual(boundaries['min_x'], 0)
        self.assertEqual(boundaries['max_x'], 20)
        self.assertEqual(boundaries['min_y'], 0)
        self.assertEqual(boundaries['max_y'], 15)
        self.assertEqual(boundaries['min_z'], 0)
        self.assertEqual(boundaries['max_z'], 5)


if __name__ == '__main__':
    unittest.main()
