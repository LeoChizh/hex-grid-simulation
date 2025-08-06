# simulation.py

import random

class HexSimulation:
    """Handles the random movement simulation with color changes."""
    def __init__(self, renderer_manager, colors):
        self.renderer_manager = renderer_manager
        self.colors = colors
        self.random_hex = renderer_manager.renderers[0]
        self.random_hex.is_highlighted = True
        self.move_counter = 0
        self.move_interval = 5
        self.running = False
    
    def _update_current_hex(self):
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
    
    def reset(self):
        """Reset simulation to initial state."""
        self.renderer_manager.reset_highlights()
        self.renderer_manager.reset_all_colors()
        self.random_hex = self.renderer_manager.renderers[0]
        self.random_hex.is_highlighted = True
        self.move_counter = 0

    
    def update(self):
        if not self.running:
            return
        
        self.move_counter += 1
        if self.move_counter >= self.move_interval:
            self._move_random_hex()
            self.move_counter = 0
    
    def _move_random_hex(self):
        direction = random.choice(['left', 'right', 'top_right', 'top_left', 'bottom_right', 'bottom_left'])
        neighbor = self.random_hex.hex.get_neighbor(direction)
        
        if not neighbor:
            return
        
        for renderer in self.renderer_manager.renderers:
            if renderer.hex == neighbor:
                self._update_current_hex()
                self._move_to_new_hex(renderer)
                break
    
