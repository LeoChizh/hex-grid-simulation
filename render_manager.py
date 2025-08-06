# renderer_manager.py

from interactive_hex import InteractiveHexRenderer

class RendererManager:
    """Manages all hexagon renderers and their colors."""
    def __init__(self, hexes, colors):
        self.base_colors = colors
        self.renderers = self._create_renderers(hexes, colors)
    
    def _create_renderers(self, hexes, colors):
        return [
            InteractiveHexRenderer(
                hex=hex,
                base_color=colors['hex_fill'],
                highlight_color=colors['hex_highlight'],
                neighbor_color=colors['neighbor_highlight'],
                border_color=colors['hex_border'],
                text_color=colors['text'],
                number=0
            )
            for hex in hexes
        ]
    
    def reset_all_colors(self):
        """Reset all hexes to their original colors."""
        for renderer in self.renderers:
            renderer.base_color = self.base_colors['hex_fill']
            renderer.number = 0
    
    def reset_highlights(self):
        for renderer in self.renderers:
            renderer.is_highlighted = False
            renderer.is_neighbor = False
    
    def draw(self, surface):
        for renderer in self.renderers:
            renderer.draw(surface)