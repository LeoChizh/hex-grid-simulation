# app.py
import pygame
import sys
from grid_generation import GridGeneration
from render_manager import RendererManager
from simulation import HexSimulation
from ui_control import UIControls


class HexGridApp:
    """Main application class with properly separated concerns."""
    
    def __init__(self):
        self._initialize_settings()
        self._initialize_pygame()
        self._initialize_components()
    
    def _initialize_settings(self):
        self.screen_width = 1800
        self.screen_height = 1000
        self.hex_radius = 20
        self.generations = 15
        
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
        pygame.init()
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Hex Grid with Random Movement")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 24)
        self.running = True
    
    def _initialize_components(self):
        center_x, center_y = self.screen_width // 2, self.screen_height // 2
        self.grid = GridGeneration(center_x, center_y, self.hex_radius, self.generations)
        self.renderer_manager = RendererManager(self.grid.hexes, self.colors)
        self.simulation = HexSimulation(self.renderer_manager, self.colors)  # Pass colors here
        self.ui_controls = UIControls(self.colors, self.font)
    
    def run(self):
        """Main game loop."""
        while self.running:
            self._handle_events()
            self._update()
            self._render()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()
    
    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.ui_controls.handle_click(event.pos, self.simulation)
    
    def _update(self):
        self.simulation.update()
    
    def _render(self):
        self.screen.fill(self.colors['background'])
        self.renderer_manager.draw(self.screen)
        self.ui_controls.draw(self.screen)
        pygame.display.flip()


if __name__ == "__main__":
    app = HexGridApp()
    app.run()