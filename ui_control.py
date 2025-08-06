# ui_controls.py

import pygame

class UIControls:
    """Manages UI buttons and interactions."""
    def __init__(self, colors, font):
        self.colors = colors
        self.font = font
        self.buttons = self._create_buttons()
    
    def _create_buttons(self):
        button_width = 150
        button_height = 50
        button_margin = 20
        start_x = 20
        
        return {
            'start': pygame.Rect(start_x, 20, button_width, button_height),
            'stop': pygame.Rect(start_x, 20 + button_height + button_margin, button_width, button_height),
            'refresh': pygame.Rect(start_x, 20 + 2 * (button_height + button_margin), button_width, button_height)
        }
    
    def draw(self, surface):
        for name, rect in self.buttons.items():
            color = self.colors['button_hover'] if self._is_mouse_over(rect) else self.colors['button']
            pygame.draw.rect(surface, color, rect, border_radius=5)
            
            text = self.font.render(name.capitalize(), True, self.colors['button_text'])
            text_x = rect.x + (rect.width - text.get_width()) // 2
            text_y = rect.y + (rect.height - text.get_height()) // 2
            surface.blit(text, (text_x, text_y))
    
    def _is_mouse_over(self, rect):
        return rect.collidepoint(pygame.mouse.get_pos())
    
    def handle_click(self, pos, simulation):
        if self.buttons['start'].collidepoint(pos):
            simulation.running = True
        elif self.buttons['stop'].collidepoint(pos):
            simulation.running = False
        elif self.buttons['refresh'].collidepoint(pos):
            simulation.reset()