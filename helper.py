import pygame 
import sys
#Pygame setup
pygame.init()
FPS = 60
Screen_width = 1000
Screen_height = 700
Screen = pygame.display.set_mode((Screen_width,Screen_height))
screen_rect = Screen.get_rect()
# Setup Fonts
font = pygame.font.Font(None, 48)
font_colour = (255,255,255)
mouse = pygame.mouse 
Draw_rect = pygame.draw.rect
display = pygame.display
Clock = pygame.time.Clock()


def check_quit(events):
    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
class Text():
    def __init__(self,text,Position,Screen= Screen,font=font,font_colour=font_colour):
        self.screen = Screen
        self.text = font.render(text, True, font_colour)
        self.rect = self.text.get_rect(midtop = Position)
    def BlitToScreen(self):
        self.screen.blit(self.text, self.rect)
    def UpdateText(self,text):
        self.text = font.render(text, True, font_colour)
        self.rect = self.text.get_rect(midtop = self.rect.midtop)
        

class Button():
    def __init__(self,Text,pos=(0,0),onclick = None, font = pygame.font.Font(None, 48) , font_colour= font_colour,):
        self.button = font.render(Text, True, font_colour)
        self.button_rect = self.button.get_rect().inflate(30,30)
        self.button_rect.midtop = pos
        self.onclick = onclick
    def RenderButton(self,screen):
        Draw_rect(screen, (70, 70, 70), self.button_rect, border_radius=15)
        screen.blit(self.button, self.button.get_rect(center = self.button_rect.center))
    def CheckPressButton(self,mouse,events):
        if not self.onclick:
            return False
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.button_rect.collidepoint(mouse.get_pos()):
                    self.onclick()
                    return True
        return False
               
        
class Menu():
    def __init__(self,mouse= mouse,screen = Screen,buttons = None,texts = None):
    # Menu Font:
        self.buttons = buttons or []
        self.texts = texts or []
        self.mouse = mouse
        self.Screen = screen
    def RenderMenu(self,events):
        # Draw the button squares with rounded corners
        self.CheckPressButton(events)
        for button in self.buttons:
            button.RenderButton(self.Screen)
        for text in self.texts:
            text.BlitToScreen()
    def CheckPressButton(self,events):
        for button in self.buttons:
            button.CheckPressButton(self.mouse,events)


