import unittest
import math
import pygame
from hexagon import Hex, HexRenderer  # Assuming your classes are in hexagon.py

class TestHex(unittest.TestCase):
    def setUp(self):
        """Create a standard hexagon for testing"""
        self.hex = Hex(100, 100, radius=50)

    def test_initial_points(self):
        """Verify point generation on init"""
        self.assertEqual(len(self.hex.points), 6)  # 6 vertices
        self.assertTrue(all(isinstance(p, tuple) for p in self.hex.points))


    def test_move_to(self):
        """Test position updates"""
        self.hex.move_to(200, 300)
        new_center_x = sum(p[0] for p in self.hex.points) / 6
        new_center_y = sum(p[1] for p in self.hex.points) / 6
        self.assertAlmostEqual(new_center_x, 200)
        self.assertAlmostEqual(new_center_y, 300)

    def test_rotation(self):
        """Verify rotation changes point order"""
        original_points = self.hex.points.copy()
        self.hex.set_rotation(math.pi/3)  # 60-degree rotation
        self.assertNotEqual(original_points, self.hex.points)  # Order should change

    def test_radius_edge_cases(self):
        """Test invalid radius handling"""
        with self.assertRaises(ValueError):
            Hex(0, 0, radius=-10)  # Negative radius
    
class TestHexRenderer(unittest.TestCase):
    def setUp(self):
        """Set up Pygame and test objects"""
        pygame.init()
        self.surface = pygame.Surface((200, 200))
        self.hex = Hex(100, 100)
        self.renderer = HexRenderer(self.hex)

    def tearDown(self):
        pygame.quit()

    def test_initialization(self):
        """Verify renderer stores hex reference"""
        self.assertIs(self.renderer.hex, self.hex)

    def test_draw(self):
        """Test that draw doesn't crash"""
        try:
            self.renderer.draw(self.surface)  # Should not raise errors
        except Exception as e:
            self.fail(f"Drawing failed: {e}")

    def test_color_changes(self):
        """Test dynamic color updates"""
        self.renderer.update_colors(fill_color=(255, 0, 0))
        self.assertEqual(self.renderer.fill_color, (255, 0, 0))

    def test_border_width(self):
        """Verify border width handling"""
        thin_renderer = HexRenderer(self.hex, border_width=1)
        thick_renderer = HexRenderer(self.hex, border_width=5)
        self.assertEqual(thin_renderer.border_width, 1)
        self.assertEqual(thick_renderer.border_width, 5)

    def test_renderer_hex_linkage(self):
        """Verify renderer updates when hex moves"""
        original_points = self.hex.points.copy()
        self.hex.move_to(150, 150)
        new_points = self.renderer.hex.points
        self.assertNotEqual(original_points, new_points)

    
if __name__ == '__main__':
    unittest.main()