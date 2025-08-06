import pygame
import sys
import random
from hexagon import GridHex
from interactive_hex import InteractiveHexRenderer


class HexGridApp:
    """Main application class for the interactive hex grid with control buttons."""
    
    def __init__(self):
        """Initialize application settings and resources."""
        self._initialize_settings()
        self._initialize_pygame()
        self._initialize_grid()
        self._initialize_simulation_state()
        self._initialize_buttons()
    
    def _initialize_settings(self):
        """Set up application configuration parameters."""
        self.screen_width = 1800
        self.screen_height = 1000
        self.hex_radius = 20
        self.generations = 15
        self.move_interval = 5  # Frames between moves
        
        self.colors = {
            'background': (240, 240, 240),
            'hex_fill': (230, 230, 230),
            'hex_highlight': (200, 100, 100),
            'neighbor_highlight': (200, 200, 100),
            'hex_border': (0, 0, 0),
            'text': (0, 0, 0),
            'button': (100, 150, 200),
            'button_hover': (150, 200, 250),
            'button_text': (255, 255, 255)
        }
    
    def _initialize_pygame(self):
        """Set up pygame and create the display window."""
        pygame.init()
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Hex Grid with Random Movement")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 24)
        self.running = True
    
    def _initialize_grid(self):
        """Create the hex grid and renderers."""
        center_x, center_y = self.screen_width // 2, self.screen_height // 2
        self.hexes = self._generate_hex_grid(center_x, center_y, self.hex_radius, self.generations)
        self.renderers = self._create_renderers(self.hexes)
    
    def _initialize_simulation_state(self):
        """Set up initial simulation state."""
        self.simulation_running = False
        self.random_hex = self.renderers[0]
        self.random_hex.is_highlighted = True
        self.move_counter = 0
    
    def _initialize_buttons(self):
        """Create control buttons for the interface."""
        button_width = 150
        button_height = 50
        button_margin = 20
        start_x = 20
        
        self.buttons = {
            'start': pygame.Rect(start_x, 20, button_width, button_height),
            'stop': pygame.Rect(start_x, 20 + button_height + button_margin, button_width, button_height),
            'refresh': pygame.Rect(start_x, 20 + 2 * (button_height + button_margin), button_width, button_height)
        }
    
    def _generate_hex_grid(self, center_x, center_y, radius, generations):
        """Generate hexagonal grid with concentric rings around center."""
        center_hex = GridHex(center_x, center_y, radius)
        hexes = [center_hex]
        
        if generations < 1:
            return hexes
        
        current_ring = center_hex.create_neighbors()
        hexes.extend(current_ring)
        
        for _ in range(1, generations):
            next_ring = []
            for hex in current_ring:
                next_ring.extend(h for h in hex.create_neighbors() if h not in hexes)
            hexes.extend(next_ring)
            current_ring = next_ring
        
        return hexes
    
    def _create_renderers(self, hexes):
        """Create interactive renderers for each hexagon."""
        return [
            InteractiveHexRenderer(
                hex=hex,
                base_color=self.colors['hex_fill'],
                highlight_color=self.colors['hex_highlight'],
                neighbor_color=self.colors['neighbor_highlight'],
                border_color=self.colors['hex_border'],
                text_color=self.colors['text'],
                number=0
            )
            for hex in hexes
        ]
    
    def _reset_highlights(self):
        """Clear all highlight states from renderers."""
        for renderer in self.renderers:
            renderer.is_highlighted = False
            renderer.is_neighbor = False
    
    def _handle_button_click(self, pos):
        """Process clicks on control buttons."""
        if self.buttons['start'].collidepoint(pos):
            self.simulation_running = True
        elif self.buttons['stop'].collidepoint(pos):
            self.simulation_running = False
        elif self.buttons['refresh'].collidepoint(pos):
            self._reset_grid()
    
    def _reset_grid(self):
        """Reset grid to initial state."""
        self._initialize_grid()
        self._initialize_simulation_state()
    
    def _move_random_hex(self):
        """Move highlighted hex to random neighbor with visual effects."""
        direction = random.choice(['left', 'right', 'top_right', 'top_left', 'bottom_right', 'bottom_left'])
        neighbor = self.random_hex.hex.get_neighbor(direction)
        
        if not neighbor:
            return
        
        for renderer in self.renderers:
            if renderer.hex == neighbor:
                self._update_current_hex_before_move()
                self._move_to_new_hex(renderer)
                break
    
    def _update_current_hex_before_move(self):
        """Update visual state of current hex before moving away."""
        self.random_hex.is_highlighted = False
        self.random_hex.number += 1
        self.random_hex.base_color = self._calculate_visited_color(self.random_hex.number)
    
    def _calculate_visited_color(self, visit_count):
        """Calculate color based on number of visits."""
        return (
            max(50, self.colors['hex_fill'][0] - (visit_count * 2)),
            max(50, self.colors['hex_fill'][1] - (visit_count * 5)),
            max(50, self.colors['hex_fill'][2] - (visit_count * 3))
        )
    
    def _move_to_new_hex(self, new_renderer):
        """Move highlight to new hex and update its appearance."""
        self.random_hex = new_renderer
        self.random_hex.is_highlighted = True
        self.random_hex.base_color = self._get_new_hex_color(self.random_hex.number)
    
    def _get_new_hex_color(self, visit_count):
        """Get appropriate color for newly visited hex."""
        if visit_count == 0:
            return tuple(random.randint(200, 255) for _ in range(3))
        return tuple(random.randint(50, 255) for _ in range(3))
    
    def _draw_buttons(self):
        """Render all control buttons with hover effects."""
        for name, rect in self.buttons.items():
            color = self.colors['button_hover'] if self._is_mouse_over_button(rect) else self.colors['button']
            pygame.draw.rect(self.screen, color, rect, border_radius=5)
            
            text = self.font.render(name.capitalize(), True, self.colors['button_text'])
            text_x = rect.x + (rect.width - text.get_width()) // 2
            text_y = rect.y + (rect.height - text.get_height()) // 2
            self.screen.blit(text, (text_x, text_y))
    
    def _is_mouse_over_button(self, button_rect):
        """Check if mouse is hovering over a button."""
        return button_rect.collidepoint(pygame.mouse.get_pos())
    
    def _handle_events(self):
        """Process all pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._handle_button_click(event.pos)
    
    def _update(self):
        """Update simulation state."""
        if not self.simulation_running:
            return
        
        self.move_counter += 1
        if self.move_counter >= self.move_interval:
            self._move_random_hex()
            self.move_counter = 0
    
    def _render(self):
        """Draw all game elements."""
        self.screen.fill(self.colors['background'])
        
        for renderer in self.renderers:
            renderer.draw(self.screen)
        
        self._draw_buttons()
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        while self.running:
            self._handle_events()
            self._update()
            self._render()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    app = HexGridApp()
    app.run()