import sys
import pygame
from helper import Clock,Screen,Menu,Text,FPS, Screen_width,font_colour,mouse,display,Screen_height
from CollisionClasses import KinematicObject,GameObject,Breakable,Player,TileSize
from Maps import load_map, Maps


      
     
def main(): 
    Breakable.Breakables.clear() 
    run = True   
    ball = KinematicObject(size=(TileSize/2,TileSize/2))
    blocks = []

    Levels = iter(Maps)
    level = next(Levels)
    Map = load_map(level) 
    print(Map)

    player = Player(size=(TileSize,TileSize/2))
    ball.setSpeed(speed=300,directions=(-4,-1))

    ball.pos = (TileSize,Screen_height-TileSize)

    player.SetPos((4*TileSize,Screen_height-TileSize))

    roof = GameObject(pos=(0,-TileSize/2), size= (TileSize*30,TileSize),colour=(0,0,0))
    wall1 = GameObject(pos=(-TileSize/2,0), size= (TileSize,TileSize*15),colour=(0,0,0))
    wall2 = GameObject(pos=(Screen_width+TileSize/2,0), size= (TileSize,TileSize*15),colour=(0,0,0))
        
    
    blocks.extend([ball,player,roof,wall1,wall2])
    blocks.extend(Map)
    speed = 1

    while run:

        events = pygame.event.get()
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if speed == 1:
                        speed = 1.5
                    else:
                        speed = 1
        Screen.fill((0,0,0))
        for b in blocks:
            running = b.update()
            if b is ball:
                run = running
        for i,b in enumerate(blocks):
            for block in  blocks[i+1:]:
                b.collision(block)
            if not run:
                break
            
        for Brick in Breakable.Breakables[:]:
            if not Brick.alive:
                blocks.remove(Brick)
                Breakable.Breakables.remove(Brick)
        if Breakable.Breakables == []:
            
            level = next(Levels,None)
            if not level:
                break
            blocks.extend(load_map(level))


        for b in blocks:
            b.draw()
            
        display.update()
        for event in events:
                if event.type == pygame.QUIT:
                    run = False
                    pygame.quit()
                    sys.exit()
        
        Clock.tick(FPS*speed)
if __name__ == "__main__":
    main()