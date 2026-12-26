
import sys
import pygame
import BlockGame
import Collisions
from helper import Screen_height,Button,Menu,Text, Screen_width,font_colour,Screen, Screen_width,Draw_rect,mouse
run = True

texts = [Text("Menu",(Screen_width/2,0),font=pygame.font.Font(None,80)),
         Text("Under development",(Screen_width/2,390),font=pygame.font.Font(None,30))]
buttons =[Button("Collisions",(Screen_width/2,300),Collisions.main),
          Button("Block Game",(Screen_width/2,150), BlockGame.main)]

Main_Menu = Menu(texts = texts,buttons=buttons)
while run:
    Screen.fill((0,0,0))
    events = pygame.event.get()
    Main_Menu.RenderMenu(events=events)
    for event in events:
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()
    
    pygame.display.update()
