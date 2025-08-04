import pygame
from hex import Hex

# Initialize pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Hexagon Display")

# Create a hexagon
hexagon = Hex(400, 300, radius=100)

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((255, 255, 255))
    pygame.draw.polygon(screen, (0, 0, 255), hexagon.get_points())
    pygame.draw.polygon(screen, (0, 0, 0), hexagon.get_points(), hexagon.border_size)
    pygame.display.flip()

pygame.quit()