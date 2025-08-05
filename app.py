import pygame
import sys
import math
from hexagon import GridHex, HexRenderer

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Hex Grid with Neighbor Highlighting")

# Colors
BACKGROUND = (240, 240, 240)
HEX_FILL = (100, 200, 100)
HEX_HIGHLIGHT = (200, 100, 100)  # Color for clicked hex
NEIGHBOR_HIGHLIGHT = (200, 200, 100)  # Color for neighbors
HEX_BORDER = (0, 0, 0)

# Hex parameters
HEX_RADIUS = 30
GRID_OFFSET_X = 300
GRID_OFFSET_Y = 300
RINGS = 1

# In generate_hex_grid:
def generate_hex_grid(center_x, center_y, radius, rings):
    hexes = []
    coord_set = set()  # Track coordinates for duplicates
    
    central_hex = GridHex(center_x, center_y, radius)
    hexes.append(central_hex)
    coord_set.add((round(central_hex.x, 6), round(central_hex.y, 6)))  # Rounded to avoid fp issues

    current_ring = [central_hex]
    
    for ring_num in range(1, rings + 1):
        next_ring = []
        
        for hex in current_ring:
            newly_created = hex.create_neighbors()
            
            for new_hex in newly_created:
                coord = (round(new_hex.x, 6), round(new_hex.y, 6))
                if coord not in coord_set:
                    coord_set.add(coord)
                    next_ring.append(new_hex)
        
        hexes.extend(next_ring)
        current_ring = next_ring
    
    return hexes

class InteractiveHexRenderer(HexRenderer):
    """Enhanced renderer that handles click interactions and displays numbers"""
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
        """Draw with appropriate color based on state and optional number"""
        if self.is_highlighted:
            color = self.highlight_color
        elif self.is_neighbor:
            color = self.neighbor_color
        else:
            color = self.base_color
        
        pygame.draw.polygon(surface, color, self.hex.points)
        pygame.draw.polygon(surface, self.border_color, self.hex.points, self.border_width)
        
        # Draw number if it exists
        if self.number is not None:
            text_surface = self.font.render(str(self.number), True, self.text_color)
            text_rect = text_surface.get_rect(center=(self.hex.x, self.hex.y))
            surface.blit(text_surface, text_rect)
    
    def set_number(self, number):
        """Set the number to display on the hex"""
        self.number = number
    
    def contains_point(self, point):
        """Check if a point is inside this hexagon"""
        # Simple rectangular hitbox for demo (proper hex collision would be better)
        hex_rect = pygame.Rect(
            self.hex.x - self.hex.radius,
            self.hex.y - self.hex.radius,
            self.hex.radius * 2,
            self.hex.radius * 2
        )
        return hex_rect.collidepoint(point)




hex_grid = generate_hex_grid(GRID_OFFSET_X, GRID_OFFSET_Y, HEX_RADIUS, RINGS)
#next_step = hex_grid[1].create_neighbors()
#hex_grid.extend(next_step)



# Create interactive renderers
renderers = []
for hex in hex_grid:
        renderers.append(InteractiveHexRenderer(
            hex, HEX_FILL, HEX_HIGHLIGHT, NEIGHBOR_HIGHLIGHT, HEX_BORDER, number=hex_grid.index(hex)
        ))

# Main game loop
clock = pygame.time.Clock()
running = True

def reset_highlights():
    """Reset all highlight states"""
    for renderer in renderers:
        renderer.is_highlighted = False
        renderer.is_neighbor = False

def highlight_neighbors(center_renderer):
    """Highlight all neighbors of the clicked hex"""
    reset_highlights()
    center_renderer.is_highlighted = True
    
    # Highlight all neighbors
    for direction in center_renderer.hex.neighbors:
        neighbor = center_renderer.hex.get_neighbor(direction)
        if neighbor:
            # Find the renderer for this neighbor hex
            for renderer in renderers:
                if renderer.hex == neighbor:
                    renderer.is_neighbor = True
                    break

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                mouse_pos = pygame.mouse.get_pos()
                for renderer in renderers:
                    if renderer.contains_point(mouse_pos):
                        highlight_neighbors(renderer)
                        break
    
    # Clear screen
    screen.fill(BACKGROUND)
    
    # Draw all hexes
    for renderer in renderers:
        renderer.draw(screen)
    
    # Update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()