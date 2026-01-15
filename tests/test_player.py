import unittest
import sys
sys.path.insert(0, '..')
from src.core.player import Player
from src.core.map import Map


class TestPlayer(unittest.TestCase):
    """Unit tests for the Player class."""
    
    def setUp(self):
        """Set up a standard map for testing."""
        self.game_map = Map(10, 10, 10)
    
    def test_initialization_valid_coordinates(self):
        """Test Player initialization with valid coordinates."""
        player = Player(5, 5, 5, self.game_map)
        self.assertEqual(player.x, 5)
        self.assertEqual(player.y, 5)
        self.assertEqual(player.z, 5)
        self.assertEqual(player.map, self.game_map)
    
    def test_initialization_at_origin(self):
        """Test Player initialization at origin (0, 0, 0)."""
        player = Player(0, 0, 0, self.game_map)
        self.assertEqual(player.x, 0)
        self.assertEqual(player.y, 0)
        self.assertEqual(player.z, 0)
    
    def test_initialization_at_max_boundary(self):
        """Test Player initialization at maximum boundary."""
        player = Player(10, 10, 10, self.game_map)
        self.assertEqual(player.x, 10)
        self.assertEqual(player.y, 10)
        self.assertEqual(player.z, 10)
    
    def test_initialization_invalid_coordinates_outside_x(self):
        """Test Player initialization with x coordinate outside boundaries."""
        with self.assertRaises(ValueError):
            Player(11, 5, 5, self.game_map)
        with self.assertRaises(ValueError):
            Player(-1, 5, 5, self.game_map)
    
    def test_initialization_invalid_coordinates_outside_y(self):
        """Test Player initialization with y coordinate outside boundaries."""
        with self.assertRaises(ValueError):
            Player(5, 11, 5, self.game_map)
        with self.assertRaises(ValueError):
            Player(5, -1, 5, self.game_map)
    
    def test_initialization_invalid_coordinates_outside_z(self):
        """Test Player initialization with z coordinate outside boundaries."""
        with self.assertRaises(ValueError):
            Player(5, 5, 11, self.game_map)
        with self.assertRaises(ValueError):
            Player(5, 5, -1, self.game_map)
    
    def test_initialization_no_map_reference(self):
        """Test Player initialization without a valid Map object."""
        with self.assertRaises(ValueError):
            Player(5, 5, 5, None)
    
    def test_get_position(self):
        """Test get_position returns correct coordinates."""
        player = Player(3, 7, 2, self.game_map)
        position = player.get_position()
        self.assertEqual(position, (3, 7, 2))
    
    def test_move_north_within_boundaries(self):
        """Test moving north within map boundaries."""
        player = Player(5, 5, 5, self.game_map)
        result = player.move_north()
        self.assertTrue(result)
        self.assertEqual(player.y, 6)
        self.assertEqual(player.x, 5)
        self.assertEqual(player.z, 5)
    
    def test_move_north_at_boundary(self):
        """Test moving north when at northern boundary."""
        player = Player(5, 10, 5, self.game_map)
        result = player.move_north()
        self.assertFalse(result)
        self.assertEqual(player.y, 10)
    
    def test_move_south_within_boundaries(self):
        """Test moving south within map boundaries."""
        player = Player(5, 5, 5, self.game_map)
        result = player.move_south()
        self.assertTrue(result)
        self.assertEqual(player.y, 4)
        self.assertEqual(player.x, 5)
        self.assertEqual(player.z, 5)
    
    def test_move_south_at_boundary(self):
        """Test moving south when at southern boundary."""
        player = Player(5, 0, 5, self.game_map)
        result = player.move_south()
        self.assertFalse(result)
        self.assertEqual(player.y, 0)
    
    def test_move_east_within_boundaries(self):
        """Test moving east within map boundaries."""
        player = Player(5, 5, 5, self.game_map)
        result = player.move_east()
        self.assertTrue(result)
        self.assertEqual(player.x, 6)
        self.assertEqual(player.y, 5)
        self.assertEqual(player.z, 5)
    
    def test_move_east_at_boundary(self):
        """Test moving east when at eastern boundary."""
        player = Player(10, 5, 5, self.game_map)
        result = player.move_east()
        self.assertFalse(result)
        self.assertEqual(player.x, 10)
    
    def test_move_west_within_boundaries(self):
        """Test moving west within map boundaries."""
        player = Player(5, 5, 5, self.game_map)
        result = player.move_west()
        self.assertTrue(result)
        self.assertEqual(player.x, 4)
        self.assertEqual(player.y, 5)
        self.assertEqual(player.z, 5)
    
    def test_move_west_at_boundary(self):
        """Test moving west when at western boundary."""
        player = Player(0, 5, 5, self.game_map)
        result = player.move_west()
        self.assertFalse(result)
        self.assertEqual(player.x, 0)
    
    def test_multiple_movements(self):
        """Test multiple movements in sequence."""
        player = Player(5, 5, 5, self.game_map)
        self.assertTrue(player.move_north())
        self.assertTrue(player.move_east())
        self.assertTrue(player.move_south())
        self.assertTrue(player.move_west())
        self.assertEqual(player.get_position(), (5, 5, 5))


if __name__ == '__main__':
    unittest.main()
