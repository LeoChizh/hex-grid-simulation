import pygame
from hexagon import HexRenderer

class InteractiveHexRenderer(HexRenderer):
    """Enhanced renderer that handles click interactions and displays numbers."""
    
    def __init__(self, hex, base_color, highlight_color, neighbor_color, border_color, 
                 text_color=(0, 0, 0), font_size=20, number=None):
        super().__init__(hex, base_color, border_color)
        self.base_color = base_color
        self.highlight_color = highlight_color
        self.neighbor_color = neighbor_color
        self.is_highlighted = False
        self.is_neighbor = False
        self.text_color = text_color
        self.font = pygame.font.SysFont(None, font_size)
        self.number = number
    
    def draw(self, surface):
        """Draw the hexagon with appropriate color and optional number."""
        color = self.get_current_color()
        pygame.draw.polygon(surface, color, self.hex.points)
        pygame.draw.polygon(surface, self.border_color, self.hex.points, self.border_width)
        
        if self.number is not None:
            self.draw_number(surface)
    
    def get_current_color(self):
        """Determine the current fill color based on state."""
        if self.is_highlighted:
            return self.highlight_color
        elif self.is_neighbor:
            return self.neighbor_color
        return self.base_color
    
    def draw_number(self, surface):
        """Draw the hexagon's number in the center."""
        text_surface = self.font.render(str(self.number), True, self.text_color)
        text_rect = text_surface.get_rect(center=(self.hex.x, self.hex.y))
        surface.blit(text_surface, text_rect)
    
    def set_number(self, number):
        """Set the number to display on the hex."""
        self.number = number
    
    def contains_point(self, point):
        """Check if a point is inside this hexagon's bounding rectangle."""
        hex_rect = pygame.Rect(
            self.hex.x - self.hex.radius,
            self.hex.y - self.hex.radius,
            self.hex.radius * 2,
            self.hex.radius * 2
        )
        return hex_rect.collidepoint(point)