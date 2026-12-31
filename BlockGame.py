import pygame
import math
import random
import itertools

from helper import Screen_height,Clock, Text,Button,Menu, Screen_width,font_colour,Screen, Screen_width,Draw_rect,mouse,font,FPS,check_quit
import sys
import json

ScaleImage = pygame.transform.scale
LoadImage = pygame.image.load

class Controller():
    def __init__(self, players=None,font = font, font_colour = font_colour,circles = None):
        self.font = font
        self.font_colour = font_colour
        self.players = players or []
        self.circles = circles or []
        self.screen = Screen
        self.level = 1
        self.score = 0

    def RenderScoreAndLevel(self):
        self.Score_font = self.font.render(f"Score: {self.score}", True, self.font_colour)
        self.Score_rect = self.Score_font.get_rect()
        self.level_font = self.font.render(f"level: {self.level}", True, self.font_colour)
        self.level_rect = self.Score_font.get_rect()
        self.level_rect.topright = (Screen_width,0)  
        self.screen.blit(self.Score_font,self.Score_rect)
        self.screen.blit(self.level_font,self.level_rect)

    def UpdateDifuculty(self):
        if self.score // self.level == 5:
            self.level += 1
            for player in self.players:
                new_speed = player.Base_speed * (1 +1.2* math.log(self.level))
                player.speed.scale_to_length(new_speed)

    def Restart(self):
        self.level = 1
        self.score = 0
        for player in self.players:
                player.Restart()
    
    def play(self,events):
        for player in self.players:
            player.draw()

        self.RenderScoreAndLevel()
        
        for player in self.players:
            Condition = player.play(events,self.screen.get_rect()) 
            if Condition[1]:
                self.score += 1
                self.UpdateDifuculty()
            if Condition[0]:
                return "Lost"
                
        
        
        
class Block():
    def __init__(self):
        self.rect = pygame.Rect(0,0,100,100)
        self.rect_coulour = (0,255,0)
        self.Base_speed = 150/FPS  
        self.speed = self.Base_speed * pygame.math.Vector2(1,1)
        self.Reset()
 
    def CheckInsideBounds(self,screen_rect):
        return screen_rect.collidepoint(self.rect.center)
    
    def GotClicked(self,mouse,events):
        if self.rect.collidepoint((mouse.get_pos())):
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1: 
                        self.Reset()
                        return True
        return False
    def Randomise_speed(self):
        self.speed = self.speed.rotate((random.uniform(0, 360)))
    def Move(self):
        self.rect.move_ip(self.speed)
    def Reset(self):
        self.rect.center = (Screen_width/2,Screen_height/2)
        self.Randomise_speed()
    def Restart(self):
        self.__init__()
    
    def play(self,events,screen):
        self.Move()
        Lost = not self.CheckInsideBounds(screen)
        scored = self.GotClicked(mouse,events)

        return (Lost,scored)
    
    def draw(self):
        Draw_rect(Screen,self.rect_coulour,self.rect)
        
        
class Circle(Block):
    def __init__(self):
        super().__init__()
        self.Base_speed = self.Base_speed*2
        self.speed = self.Base_speed * pygame.math.Vector2(1,1)
        self.rect_coulour = (255,0,0)
        self.Current_timer = 0
        self.DeltaTime = 0
        self.image_sprite = [
                                ScaleImage(LoadImage(f"Sprites/Angry Faces{i}.png").convert_alpha(), (100, 100)) for i in range(1,6)
                            ]
        self.frames = itertools.cycle(self.image_sprite)
        self.CurrentImage = next(self.frames)

        
    def draw(self):
        Screen.blit(self.CurrentImage,self.rect)
    def Reset(self):
        self.rect.center = (Screen_width/2,Screen_height/2)
    def SetDirection(self):
        mouse_pos = pygame.Vector2(mouse.get_pos())
        direction = mouse_pos - self.rect.center
        direction.scale_to_length(self.Base_speed)
        self.speed = direction
    def play(self,events,screen):
        self.Move()
        scored = not self.CheckInsideBounds(screen)
        Lost = self.GotClicked(mouse,events)
        self.Current_timer += 1
        self.DeltaTime = self.Current_timer % 8
        if self.Current_timer >= 60:
            self.SetDirection()
            self.Current_timer = 0

        elif self.DeltaTime == 7 and self.Current_timer < 50: 
            self.CurrentImage = next(self.frames)
            
        
        if scored:
            self.Reset()
        return (Lost,scored)
    
      
      
        
def main():
    
    def go(new_state):
        def inner():
            nonlocal state
            state = new_state
        return inner
    def HowManyPlayer(num):
        def inner():
            nonlocal Blocks
            Blocks.clear()
            for i in range(num):
                Blocks.append(Block())
                Blocks.append(Circle())
        return inner
    with open("score.json","r") as f:
        data = json.load(f) 

    highscore = data["Score"]
                
    Menu_buttons = [Button("Restart",(Screen_width/2,150), go("Game")),
                            Button("Quit",(Screen_width/2,250),go("Quit")),
                            Button("Credits",(Screen_width/2,350),go("Credits")),
                            Button("One",(Screen_width/3,500),HowManyPlayer(1)),
                            Button("Two",(Screen_width/2,500),HowManyPlayer(2)),
                            Button("Three",(2*Screen_width/3,500),HowManyPlayer(3))
                            ]

    Credits_texts = [Text("Credits",(Screen_width/2,0)),
            Text("Programmer: Jason Azab",(Screen_width/2,200))]
    highscore_text = Text(f"High Score: {highscore}",(120,0))
    Menu_texts = [Text("Menu",(Screen_width/2,0),font = pygame.font.Font(None,80)),
                Text("How Many blocks? ",(Screen_width/2,450)),
                highscore_text
                ]
    Menu1 = Menu(mouse,buttons = Menu_buttons, texts = Menu_texts)
    Credits_screen = Menu(buttons=[Button("Back to Menu",pos =(Screen_width/2,300),onclick = go("Menu"))],texts=Credits_texts)

    Blocks = [Block(),Circle()]
    Controls = Controller(players=Blocks)
    state = "Menu"
    run = True
    while run:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if state == "Game":
                    state = "Pause"
                elif state == "Pause":
                    state = "Game"
        if state != "Pause":
            Screen.fill((0,0,0))

        if state == "Game":
            if  Controls.play(events) == "Lost":
                if Controls.score > highscore:
                    highscore = Controls.score
                highscore_text.__init__(f"High Score: {highscore}",(120,0))
                Highscore_dict = {"Score": highscore}
                with open("score.json", "w") as f:
                    json.dump(Highscore_dict,f)
                    
                state ="Menu"
        
        elif state == "Menu":
            Menu1.RenderMenu(events)
            if state == "Game":
                Controls.Restart()
        
        elif state =="Quit":
            run = False
        
        elif state == "Pause":
            Pause = Text("Pause",(Screen_width/2,Screen_height/2))
            Pause.BlitToScreen()
        
        elif state == "Credits":
            Credits_screen.RenderMenu(events)
            
            
        check_quit(events)
        
            

        pygame.display.update()
        Clock.tick(60)
if __name__ == "__main__":
    main()