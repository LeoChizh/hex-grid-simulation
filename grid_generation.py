# grid_generation.py

from hexagon import GridHex

class GridGeneration:
    """Handles hexagonal grid creation and management."""
    def __init__(self, center_x, center_y, radius, generations):
        self.hexes = self._generate_hex_grid(center_x, center_y, radius, generations)
    
    def _generate_hex_grid(self, center_x, center_y, radius, generations):
        """Generate hexagonal grid with concentric rings."""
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