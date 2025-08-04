import math
import pygame

class Hex:
    """Pure hexagon geometry without rendering dependencies."""
    
    sides = 6  # Constant for all hexagons
    
    def __init__(self, x, y, radius=150, rotation=-math.pi/6):
        """
        Args:
            x, y: Center position
            radius: Distance from center to vertices
            rotation: Angle offset in radians (-π/6 = flat bottom)
        """

        if radius < 0:
            raise ValueError(f"Radius must be positive, got {radius}")
        
        self.x = x
        self.y = y
        self.radius = radius
        self.rotation = rotation
        self._points = []  # Relative to center
        self._abs_points = []  # Absolute coordinates
        
        self._calculate_points()
    
    def _calculate_points(self):
        """Update both point sets when position/rotation changes."""
        self._points = []
        for i in range(self.sides):
            angle = 2 * math.pi * i / self.sides + self.rotation
            self._points.append((
                math.cos(angle) * self.radius,
                math.sin(angle) * self.radius
            ))
        self._update_absolute_points()
    
    def _update_absolute_points(self):
        """Convert to screen coordinates."""
        self._abs_points = [(x + self.x, y + self.y) for x, y in self._points]
    
    @property
    def points(self):
        """Get absolute points (read-only)."""
        return self._abs_points
    
    def move_to(self, new_x, new_y):
        """Reposition the hexagon."""
        self.x, self.y = new_x, new_y
        self._update_absolute_points()
    
    def set_rotation(self, new_rotation):
        """Change orientation (radians)."""
        self.rotation = new_rotation
        self._calculate_points()


class HexRenderer:
    """Handles Pygame-specific drawing of Hex objects."""
    
    def __init__(self, hex, fill_color=(0, 0, 255), border_color=(0, 0, 0), border_width=2):
        """
        Args:
            hex: Hex instance to render
            fill_color: RGB fill color
            border_color: RGB border color
            border_width: Pixel width of border
        """
        self.hex = hex
        self.fill_color = fill_color
        self.border_color = border_color
        self.border_width = border_width
    
    def draw(self, surface):
        """Draw the hexagon on a Pygame surface."""
        if len(self.hex.points) >= 3:  # Ensure valid polygon
            pygame.draw.polygon(surface, self.fill_color, self.hex.points)
            pygame.draw.polygon(surface, self.border_color, self.hex.points, self.border_width)
    
    def update_colors(self, fill_color=None, border_color=None):
        """Dynamically change colors."""
        if fill_color:
            self.fill_color = fill_color
        if border_color:
            self.border_color = border_color
   