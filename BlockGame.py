import pygame
import math
import random
from helper import Screen_height,Clock, Text,Button,Menu, Screen_width,font_colour,Screen, Screen_width,Draw_rect,mouse,font,FPS
import sys
import json



class Controller():
    def __init__(self,screen = Screen, players=None,font = font, font_colour = font_colour,circles = None):
        self.font = font
        self.font_colour = font_colour
        self.players = players or []
        self.circles = circles or []
        self.screen = Screen
        self.level = 1
        self.score = 0
        self.UpdateScoreText()
        self.UpdateLevelText()
    def UpdateScoreText(self):
        self.Score_font = self.font.render(f"Score: {self.score}", True, self.font_colour)
        self.Score_rect = self.Score_font.get_rect()
    def UpdateLevelText(self):
        self.level_font = self.font.render(f"level: {self.level}", True, self.font_colour)
        self.level_rect = self.Score_font.get_rect()
        self.level_rect.topright = (Screen_width,0)
    def RenderScoreAndLevel(self):      
        self.screen.blit(self.Score_font,self.Score_rect)
        self.screen.blit(self.level_font,self.level_rect)
    def Update_Level(self):
        if self.score // self.level == 5:
            self.level += 1
            self.UpdateLevelText()
            return True
        return False
    def UpdateDifuculty(self):
        if self.Update_Level():
            for player in self.players:
                new_speed = player.Base_speed * (1 +1.2* math.log(self.level))
                player.speed.scale_to_length(new_speed)
                print(f"New speed: {player.speed.length()*FPS}")

    def Restart(self):
        self.level = 1
        self.score = 0
        self.UpdateScoreText()
        self.UpdateLevelText()
        for player in self.players:
                player.Restart()
        

    def UpdateScore(self):
        self.score += 1
        self.UpdateScoreText()
    def play(self,events):
        for player in self.players:
            player.draw()

        self.RenderScoreAndLevel()
        for player in self.players:
            Condition = player.play(events,self.screen.get_rect()) 
            if Condition[1]:
                self.UpdateScore()
                self.UpdateDifuculty()
            if Condition[0]:
                return "Lost"
                
        
        
        
class Block():
    def __init__(self):
        self.player = pygame.Rect(0,0,100,100)
        self.Player_coulour = (0,255,0)
        self.Base_speed = 150/FPS  
        self.speed = self.Base_speed * pygame.math.Vector2(1,1)
        self.Reset()
    def CheckcollisionWithMouse(self, mouse):
        return self.player.collidepoint((mouse.get_pos()))
    
    def CheckInsideBounds(self,screen_rect):
        return screen_rect.collidepoint(self.player.center)
    
    def CheckScoreAPoint(self,mouse,events):
        if self.CheckcollisionWithMouse(mouse):
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1: 
                        self.Reset()
                        return True
        return False
    def Randomise_speed(self):
        self.speed = self.speed.rotate((random.uniform(0, 360)))
    def Move(self):
        self.player.move_ip(self.speed)
    def Reset(self):
        self.player.center = (Screen_width/2,Screen_height/2)
        self.Randomise_speed()
    def Restart(self):
        self.__init__()
    def play(self,events,screen):
        self.Move()
        Lost = not self.CheckInsideBounds(screen)
        scored = self.CheckScoreAPoint(mouse,events)

        return (Lost,scored)
    def draw(self):
        Draw_rect(Screen,self.Player_coulour,self.player)
class Circle(Block):
    def __init__(self):
        super().__init__()
        self.Player_coulour = (255,0,0)
    def draw(self):
        pygame.draw.circle(Screen,self.Player_coulour,self.player.center,self.player.height/2)
    def CheckScoreAPoint(self, mouse, events):
        return super().CheckScoreAPoint(mouse, events)
    def play(self,events,screen):
        self.Move()
        scored = not self.CheckInsideBounds(screen)
        Lost = self.CheckScoreAPoint(mouse,events)
        if scored:
            self.__init__()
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

    Blocks = [Block()]
    Circles = [Circle()]
    Controls = Controller(players=Blocks,circles=Circles)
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
            
            
        for event in events:
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()
        
            

        pygame.display.update()
        Clock.tick(60)
if __name__ == "__main__":
    main()