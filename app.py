import pygame
import sys
import random
from hexagon import GridHex
from interactive_hex import InteractiveHexRenderer

class HexGridApp:
    """Main application class for the interactive hex grid."""
    
    def __init__(self):
        """Initialize the application with settings and resources."""
        self.screen_width = 1800
        self.screen_height = 1000
        self.hex_radius = 20
        self.generations = 15
        
        # Color definitions
        self.colors = {
            'background': (240, 240, 240),
            'hex_fill': (230, 230, 230),
            'hex_highlight': (200, 100, 100),
            'neighbor_highlight': (200, 200, 100),
            'hex_border': (0, 0, 0),
            'text': (0, 0, 0)
        }
        
        self.init_pygame()
        self.create_hex_grid()
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Set up for random movement
        self.random_hex = self.renderers[0]
        self.random_hex.is_highlighted = True
        self.move_counter = 0
        self.color_change_counter = 0
    
    def init_pygame(self):
        """Initialize pygame and create the display surface."""
        pygame.init()
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Hex Grid with Random Movement")
    
    def create_hex_grid(self):
        """Generate the hex grid and create interactive renderers."""
        center_x, center_y = self.screen_width // 2, self.screen_height // 2
        self.hexes = self.generate_hex_grid(center_x, center_y, self.hex_radius, self.generations)
        self.renderers = self.create_renderers(self.hexes)
    
    def generate_hex_grid(self, center_x, center_y, radius, generations):
        """
        Generate a hexagonal grid with concentric rings around a center hex.
        
        Args:
            center_x, center_y: Center position for the grid
            radius: Radius of each hexagon
            generations: Number of concentric rings to generate
            
        Returns:
            List of GridHex objects in the generated grid
        """
        center_hex = GridHex(center_x, center_y, radius)
        hexes = [center_hex]
        
        if generations < 1:
            return hexes
        
        current_ring = center_hex.create_neighbors()
        hexes.extend(current_ring)
        
        for _ in range(1, generations):
            next_ring = []
            for hex in current_ring:
                for new_hex in hex.create_neighbors():
                    if new_hex not in hexes:
                        next_ring.append(new_hex)
            
            hexes.extend(next_ring)
            current_ring = next_ring
        
        return hexes
    
    def create_renderers(self, hexes):
        """Create interactive renderers for each hexagon."""
        renderers = []
        for hex in hexes:
            renderer = InteractiveHexRenderer(
                hex=hex,
                base_color=self.colors['hex_fill'],
                highlight_color=self.colors['hex_highlight'],
                neighbor_color=self.colors['neighbor_highlight'],
                border_color=self.colors['hex_border'],
                text_color=self.colors['text'],
                number=0
            )
            renderers.append(renderer)
        return renderers
    
    def reset_highlights(self):
        """Reset all highlight states."""
        for renderer in self.renderers:
            renderer.is_highlighted = False
            renderer.is_neighbor = False
    
    def move_random_hex(self):
        """Move the randomly selected hex to a neighboring position with enhanced visual effects.
        
        Features:
        - Smooth color transitions for both current and new hex
        - Number increments that affect color in a predictable way
        - First visits get brighter colors than subsequent visits
        """
        # Define all possible directions
        directions = ['left', 'right', 'top_right', 'top_left', 'bottom_right', 'bottom_left']
        
        # Choose a random direction
        direction = random.choice(directions)
        
        # Get neighbor in chosen direction
        neighbor = self.random_hex.hex.get_neighbor(direction)
        
        if neighbor:
            # Find the renderer for this neighbor
            for renderer in self.renderers:
                if renderer.hex == neighbor:
                    # Update current hex before moving
                    self.random_hex.is_highlighted = False
                    self.random_hex.number += 1
                    
                    # Calculate new color based on visit count (minimum 50 for each channel)
                    r = max(50, self.colors['hex_fill'][0] - (self.random_hex.number * 2))
                    g = max(50, self.colors['hex_fill'][1] - (self.random_hex.number * 5))
                    b = max(50, self.colors['hex_fill'][2] - (self.random_hex.number * 3))
                    self.random_hex.base_color = (r, g, b)
                    
                    # Move to new hex
                    self.random_hex = renderer
                    self.random_hex.is_highlighted = True
                    
                    # Set new hex color - brighter if first visit
                    if self.random_hex.number == 0:
                        self.random_hex.base_color = (
                            random.randint(200, 255),
                            random.randint(200, 255),
                            random.randint(200, 255)
                        )
                    else:
                        self.random_hex.base_color = (
                            random.randint(50, 255),
                            random.randint(50, 255),
                            random.randint(50, 255)
                        )
                    
                    # Increment visit count for new hex
                    self.random_hex.number += 1
                    break
    
    def handle_events(self):
        """Process all pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    def update(self):
        """Update game state."""
        self.move_counter += 1
        
        # Move the random hex and change its color every 30 frames (0.5 seconds at 60 FPS)
        if self.move_counter >= 5:
            self.move_random_hex()
            self.move_counter = 0
    
    def render(self):
        """Render all game elements."""
        self.screen.fill(self.colors['background'])
        for renderer in self.renderers:
            renderer.draw(self.screen)
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    app = HexGridApp()
    app.run()