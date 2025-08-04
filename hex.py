import math

class Hex:
    """A class representing a hexagon with configurable position, size, and rotation."""
    
    sides = 6  # Class constant - all hexagons have 6 sides
    
    def __init__(self, x, y, radius=150, rotation=-math.pi/6):
        """
        Initialize a hexagon.
        
        Args:
            x, y: Center coordinates of the hexagon
            radius: Distance from center to vertices
            rotation: Angle in radians (-π/6 gives flat bottom)
        """
        self.radius = radius
        self.border_size = 2
        self.x = x
        self.y = y
        self.rotation = rotation
        self.points = []
        self.abs_points = []
        
        self._calculate_points()
    
    def _calculate_points(self):
        """Calculate both relative and absolute points."""
        self._calculate_rel_hexagon_points()
        self._calculate_abs_hexagon_points()
    
    def _calculate_rel_hexagon_points(self):
        """Calculate points relative to (0,0)."""
        self.points = []
        for i in range(self.sides):
            angle = 2 * math.pi * i / self.sides + self.rotation
            x = math.cos(angle) * self.radius
            y = math.sin(angle) * self.radius
            self.points.append((x, y))
    
    def _calculate_abs_hexagon_points(self):
        """Convert to absolute coordinates."""
        self.abs_points = [(x + self.x, y + self.y) for (x, y) in self.points]
    
    def print_points(self):
        """Print all points with numbering."""
        for i, (x, y) in enumerate(self.abs_points, 1):
            print(f"{i:2}. x={x:7.2f} y={y:7.2f}")
    
    def get_points(self):
        """Return absolute points as list of tuples."""
        return self.abs_points
    
    def move_to(self, new_x, new_y):
        """Move hexagon to new coordinates."""
        self.x, self.y = new_x, new_y
        self._calculate_points()
    
    def set_rotation(self, new_rotation):
        """Set new rotation angle in radians."""
        self.rotation = new_rotation
        self._calculate_points()


if __name__ == '__main__':
    # Example usage
    print("Hexagon with flat bottom:")
    hexagon = Hex(10, 10)
    hexagon.print_points()
    
    print("\nHexagon with point at bottom (no rotation):")
    pointy_hex = Hex(10, 10, rotation=0)
    pointy_hex.print_points()







   