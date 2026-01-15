import unittest
import sys
sys.path.insert(0, '..')
from src.core.player import Player
from src.core.map import Map


class TestPlayerMapIntegration(unittest.TestCase):
    """Integration tests for Player and Map interaction."""
    
    def setUp(self):
        """Set up a standard map for integration testing."""
        self.game_map = Map(10, 10, 10)
    
    def test_player_movement_sequence_multiple_directions(self):
        """Test player movement sequence with multiple moves in different directions."""
        player = Player(5, 5, 5, self.game_map)
        
        # Move north twice
        self.assertTrue(player.move_north())
        self.assertEqual(player.get_position(), (5, 6, 5))
        self.assertTrue(player.move_north())
        self.assertEqual(player.get_position(), (5, 7, 5))
        
        # Move east three times
        self.assertTrue(player.move_east())
        self.assertEqual(player.get_position(), (6, 7, 5))
        self.assertTrue(player.move_east())
        self.assertEqual(player.get_position(), (7, 7, 5))
        self.assertTrue(player.move_east())
        self.assertEqual(player.get_position(), (8, 7, 5))
        
        # Move south once
        self.assertTrue(player.move_south())
        self.assertEqual(player.get_position(), (8, 6, 5))
        
        # Move west twice
        self.assertTrue(player.move_west())
        self.assertEqual(player.get_position(), (7, 6, 5))
        self.assertTrue(player.move_west())
        self.assertEqual(player.get_position(), (6, 6, 5))
    
    def test_player_reaching_and_bouncing_off_boundaries(self):
        """Test player reaching boundaries and attempting to move beyond them."""
        player = Player(5, 5, 5, self.game_map)
        
        # Move to northern boundary
        for _ in range(5):
            self.assertTrue(player.move_north())
        self.assertEqual(player.get_position(), (5, 10, 5))
        
        # Attempt to move beyond northern boundary
        self.assertFalse(player.move_north())
        self.assertEqual(player.get_position(), (5, 10, 5))
        
        # Move to eastern boundary
        for _ in range(5):
            self.assertTrue(player.move_east())
        self.assertEqual(player.get_position(), (10, 10, 5))
        
        # Attempt to move beyond eastern boundary
        self.assertFalse(player.move_east())
        self.assertEqual(player.get_position(), (10, 10, 5))
        
        # Move to southern boundary
        for _ in range(10):
            self.assertTrue(player.move_south())
        self.assertEqual(player.get_position(), (10, 0, 5))
        
        # Attempt to move beyond southern boundary
        self.assertFalse(player.move_south())
        self.assertEqual(player.get_position(), (10, 0, 5))
        
        # Move to western boundary
        for _ in range(10):
            self.assertTrue(player.move_west())
        self.assertEqual(player.get_position(), (0, 0, 5))
        
        # Attempt to move beyond western boundary
        self.assertFalse(player.move_west())
        self.assertEqual(player.get_position(), (0, 0, 5))
    
    def test_player_navigation_around_map_perimeter(self):
        """Test player navigation around the entire map perimeter."""
        player = Player(0, 0, 5, self.game_map)
        
        # Start at southwest corner (0, 0)
        self.assertEqual(player.get_position(), (0, 0, 5))
        
        # Move along southern edge to southeast corner
        for _ in range(10):
            self.assertTrue(player.move_east())
        self.assertEqual(player.get_position(), (10, 0, 5))
        
        # Move along eastern edge to northeast corner
        for _ in range(10):
            self.assertTrue(player.move_north())
        self.assertEqual(player.get_position(), (10, 10, 5))
        
        # Move along northern edge to northwest corner
        for _ in range(10):
            self.assertTrue(player.move_west())
        self.assertEqual(player.get_position(), (0, 10, 5))
        
        # Move along western edge back to southwest corner
        for _ in range(10):
            self.assertTrue(player.move_south())
        self.assertEqual(player.get_position(), (0, 0, 5))


if __name__ == '__main__':
    unittest.main()
