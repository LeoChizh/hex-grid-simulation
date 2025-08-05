#hexagon.py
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
   
class GridHex(Hex):
    """
    Enhanced hexagon class with neighbor management for game grids.
    Inherits from base Hex class and adds directional neighbor relationships.
    """
    
    # Direction constants for type safety and autocompletion
    TOP_LEFT = 'top_left'
    TOP_RIGHT = 'top_right'
    LEFT = 'left'
    RIGHT = 'right'
    BOTTOM_LEFT = 'bottom_left'
    BOTTOM_RIGHT = 'bottom_right'
    
    def __init__(self, x, y, radius=150):
        """
        Initialize a grid-ready hexagon with neighbor tracking
        Args:
            x, y: Center coordinates
            radius: Hexagon size
        """
        super().__init__(x, y, radius)
        
        # Neighbor storage dictionary
        self._neighbors = {
            self.TOP_LEFT: None,
            self.TOP_RIGHT: None,
            self.LEFT: None,
            self.RIGHT: None,
            self.BOTTOM_LEFT: None,
            self.BOTTOM_RIGHT: None
        }
        
    def set_neighbor(self, direction, hex_cell, bidirectional=True):
        """
        Set adjacent hexagon in specified direction
        Args:
            direction: One of the direction constants (TOP_LEFT, etc.)
            hex_cell: GridHex instance to set as neighbor
            bidirectional: If True, automatically sets reciprocal relationship
        """
        if direction not in self._neighbors:
            raise ValueError(f"Invalid direction. Use: {list(self._neighbors.keys())}")
        
        self._neighbors[direction] = hex_cell
        
        if bidirectional and hex_cell is not None:
            opposite_dir = self._get_opposite_direction(direction)
            hex_cell._neighbors[opposite_dir] = self
    
    def _get_opposite_direction(self, direction):
        """Returns the reciprocal direction for automatic linking"""
        opposites = {
            self.TOP_LEFT: self.BOTTOM_RIGHT,
            self.TOP_RIGHT: self.BOTTOM_LEFT,
            self.LEFT: self.RIGHT,
            self.RIGHT: self.LEFT,
            self.BOTTOM_LEFT: self.TOP_RIGHT,
            self.BOTTOM_RIGHT: self.TOP_LEFT
        }
        return opposites[direction]
    
    def get_neighbor(self, direction):
        """Retrieve neighbor in specified direction"""
        return self._neighbors.get(direction)
    
    @property
    def neighbors(self):
        """Returns dictionary of existing neighbors (non-None values)"""
        return {k: v for k, v in self._neighbors.items() if v is not None}
    
    def debug_print_neighbors(self):
        """Debug helper to visualize connections"""
        print(f"Hex at ({self.x}, {self.y}) neighbors:")
        for dir, neighbor in self.neighbors.items():
            if neighbor:
                print(f"  {dir}: ({neighbor.x}, {neighbor.y})")
            else:
                print(f"  {dir}: None")

    def neighbor_side(self, grid_hex):
        """
        Determines which side of the current hex the neighbor is on.
        Returns one of the direction constants (TOP_LEFT, TOP_RIGHT, etc.)
        
        Args:
            grid_hex: The neighboring GridHex to check
            
        Returns:
            str: The direction constant where the neighbor is located
            
        Raises:
            ValueError: If the hex is not a direct neighbor
        """
        if not isinstance(grid_hex, GridHex):
            raise ValueError("Input must be a GridHex instance")
        
        dx = grid_hex.x - self.x
        dy = grid_hex.y - self.y
        distance = math.sqrt(dx**2 + dy**2)
        
        # Check if hexes are actually neighbors
        max_distance = self.radius * 2.0  # 2*radius is maximum between adjacent hex centers
        if distance > max_distance + 1e-6:  # Small tolerance for floating point
            raise ValueError(f"Hex is not a direct neighbor (distance {distance:.2f} > {max_distance:.2f})")
        
        angle = math.atan2(dy, dx)
        
        # Normalize angle to [0, 2π)
        if angle < 0:
            angle += 2 * math.pi
        
        # Hex direction angle ranges (60° sectors offset by 30°)
        angle_ranges = {
            self.RIGHT: (-math.pi/6, math.pi/6),
            self.TOP_RIGHT: (math.pi/6, math.pi/2),
            self.TOP_LEFT: (math.pi/2, 5*math.pi/6),
            self.LEFT: (5*math.pi/6, 7*math.pi/6),
            self.BOTTOM_LEFT: (7*math.pi/6, 3*math.pi/2),
            self.BOTTOM_RIGHT: (3*math.pi/2, 11*math.pi/6)
        }
        
        # Find which sector the angle falls into
        for direction, (start, end) in angle_ranges.items():
            # Handle wrap-around for negative start angle
            effective_angle = angle
            if start < 0:
                if angle >= 2*math.pi + start:
                    effective_angle = angle - 2*math.pi
            
            if start <= effective_angle < end:
                return direction
        
        # If we get here, return RIGHT as default (for angles near 2π)
        return self.RIGHT
        

    def create_neighbors(self):
        """
        Creates missing neighboring hexes and establishes all connections.
        Returns list of newly created hexes only.
        """
        radius = self.radius
        hex_width = math.sqrt(3) * radius
        hex_height = 1.5 * radius

        # Hexagonal directions and offsets
        directions = [
            (self.RIGHT, (hex_width, 0)),
            (self.TOP_RIGHT, (hex_width/2, -hex_height)),
            (self.TOP_LEFT, (-hex_width/2, -hex_height)),
            (self.LEFT, (-hex_width, 0)),
            (self.BOTTOM_LEFT, (-hex_width/2, hex_height)),
            (self.BOTTOM_RIGHT, (hex_width/2, hex_height))
        ]

        # Track newly created hexes separately
        newly_created = []
        surrounding_hexes = []

        for direction, (dx, dy) in directions:
            existing = self.get_neighbor(direction)
            if existing:
                surrounding_hexes.append(existing)
            else:
                new_hex = GridHex(self.x + dx, self.y + dy, radius)
                self.set_neighbor(direction, new_hex)
                surrounding_hexes.append(new_hex)
                newly_created.append(new_hex)

        # Connect neighbors in one circular pass
        if len(surrounding_hexes) > 1:
            prev_hex = surrounding_hexes[-1]
            for current_hex in surrounding_hexes:
                try:
                    # Connect current to previous (clockwise)
                    dir_to_prev = current_hex.neighbor_side(prev_hex)
                    current_hex.set_neighbor(dir_to_prev, prev_hex, bidirectional=True)
                    
                    # Connect previous to current (counter-clockwise)
                    dir_to_current = prev_hex.neighbor_side(current_hex)
                    prev_hex.set_neighbor(dir_to_current, current_hex, bidirectional=True)
                except ValueError:
                    pass
                
                prev_hex = current_hex

        return newly_created
    
