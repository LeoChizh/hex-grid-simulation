import pygame
import sys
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
            'hex_fill': (100, 200, 100),
            'hex_highlight': (200, 100, 100),
            'neighbor_highlight': (200, 200, 100),
            'hex_border': (0, 0, 0),
            'text': (0, 0, 0)
        }
        
        self.init_pygame()
        self.create_hex_grid()
        self.clock = pygame.time.Clock()
        self.running = True
    
    def init_pygame(self):
        """Initialize pygame and create the display surface."""
        pygame.init()
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Hex Grid with Neighbor Highlighting")
    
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
        for idx, hex in enumerate(hexes):
            renderer = InteractiveHexRenderer(
                hex=hex,
                base_color=self.colors['hex_fill'],
                highlight_color=self.colors['hex_highlight'],
                neighbor_color=self.colors['neighbor_highlight'],
                border_color=self.colors['hex_border'],
                text_color=self.colors['text'],
                number=idx
            )
            renderers.append(renderer)
        return renderers
    
    def reset_highlights(self):
        """Reset all highlight states."""
        for renderer in self.renderers:
            renderer.is_highlighted = False
            renderer.is_neighbor = False
    
    def highlight_neighbors(self, center_renderer):
        """Highlight all neighbors of the clicked hex."""
        self.reset_highlights()
        center_renderer.is_highlighted = True
        
        for direction in center_renderer.hex.neighbors:
            neighbor = center_renderer.hex.get_neighbor(direction)
            if neighbor:
                for renderer in self.renderers:
                    if renderer.hex == neighbor:
                        renderer.is_neighbor = True
                        break

    def highlight_directional_neighbor(self, center_renderer, direction):
        """Highlight only the neighbor in the specified direction of the clicked hex.
        
        Args:
            center_renderer: The renderer object of the center hexagon
            direction: The direction to highlight one of: 'left', 'rigth', 'top_right', 'top_left', 'bottom_right', 'bottom_left'
        """
        # First reset any existing highlights
        self.reset_highlights()
        
        # Highlight the center hex
        center_renderer.is_highlighted = True
        
        # Get the neighbor in the specified direction
        neighbor = center_renderer.hex.get_neighbor(direction)
        
        # If neighbor exists in this direction
        if neighbor:
            # Find and highlight its renderer
            for renderer in self.renderers:
                if renderer.hex == neighbor:
                    renderer.is_neighbor = True
                    return  # Found and highlighted, we're done
    
    def handle_events(self):
        """Process all pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_click(pygame.mouse.get_pos())
    
    def handle_click(self, mouse_pos):
        """Handle mouse click events."""
        for renderer in self.renderers:
            if renderer.contains_point(mouse_pos):
                self.highlight_neighbors(renderer)
                break
    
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
            self.render()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    app = HexGridApp()
    app.run()