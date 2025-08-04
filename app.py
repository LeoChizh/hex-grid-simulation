import pygame
from hexagon import Hex, HexRenderer


# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))

# Create hexagon and renderer
hexagon = Hex(400, 300, radius=100)
renderer = HexRenderer(hexagon, fill_color=(255, 0, 0))  # Red hexagon

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((255, 255, 255))  # White background
    renderer.draw(screen)
    pygame.display.flip()

pygame.quit()