import pygame
from helper import Screen, FPS, Draw_rect,mouse
import os
import math
import random
        
TileSize = 100  
class GameObject():
    screen = Screen
    def __init__(self, pos = (100,100), size = (100,100),colour = (0,255,0)):
        self.pos = pygame.math.Vector2(pos)
        self.rect = pygame.Rect((0,0),size)
        self.rect.center = pos
        self.colour = colour
    def SetPos(self,NewPos):
        self.pos = pygame.Vector2(NewPos)
    def draw(self):
        Draw_rect(GameObject.screen,self.colour,self.rect)
    def CheckcollisionWithMouse(self, mouse):
        return self.rect.collidepoint((mouse.get_pos()))
    def update(self):
        self.rect.center = self.pos
    def CheckInsideBounds(self):
        return GameObject.screen.get_rect().collidepoint(self.rect.center)
    def Reset(self):
        pass
    def Restart(self):
        self.__init__()
    def collision(self,other):
        if not isinstance(other,GameObject):
            return (False,)
        
        if self.rect.colliderect(other.rect):
            self.onHit(other)
            other.onHit(self)
            return (True,type(self),type(other), self.rect.clip(other.rect))
        return (False,type(self),type(other))
    def onHit(self,other):
        pass
    
    
class KinematicObject(GameObject):
    def __init__(self,pos = (100,100), size = (100,100),colour = (0,255,0),speed= 150,direction = (1,1)):
        super().__init__(pos=pos,size=size,colour = colour)
        self.effect = None
        self.effect_time = 0

        self.Base_speed = speed/FPS
        self.speed = self.Base_speed * pygame.math.Vector2(direction)
        
        
    def setSpeed(self,speed = None,directions = None):
        if speed is None:
            speed = self.speed.length()*FPS
        if directions is None:
            try:
                directions = self.speed.normalize() 
            except:
                directions = (0,0)       
        self.speed =  pygame.math.Vector2(directions).normalize()*(speed/FPS)
        self.Base_speed = speed/FPS
    def onHit(self,other):
        clipRect = self.rect.clip(other.rect)
        width =clipRect.width  
        height = clipRect.height

        if width < height:

            if isinstance(other,KinematicObject):
                self.speed.x, other.speed.x = other.speed.x,self.speed.x
            elif  isinstance(other, GameObject):
                if not type(other) == Player:    
                    self.speed.x *= -1


            if self.rect.centerx < other.rect.centerx:
                self.rect.right = other.rect.left
            else:
                self.rect.left = other.rect.right
        if width > height:

            if isinstance(other,KinematicObject):
                self.speed.y, other.speed.y = other.speed.y,self.speed.y
            elif isinstance(other,GameObject):
                if not type(other) == Player: 
                    self.speed.y *= -1

            if self.rect.centery < other.rect.centery:
                self.rect.bottom = other.rect.top
            else:
                self.rect.top = other.rect.bottom
        self.pos = pygame.math.Vector2(self.rect.center)
        pass
            
    def update(self):
        if self.effect:
            if self.effect_time > 0:
                self.effect()
                self.effect_time -= 1
            else:
                self.effect = None
        self.pos += self.speed
        self.rect.center = self.pos
        self.speed.y += 0.1/FPS
        if not self.CheckInsideBounds():
            if self.pos.y > GameObject.screen.height:
                return False
            self.speed.x *= -1
        return True
class Player(GameObject):
    def __init__(self, pos=(100, 100), size=(100, 100), colour=(0, 255, 0)):
        super().__init__(pos, size, colour)
        self.speed = pygame.Vector2(0,0)
    def update(self):
        self.speed  =  (mouse.get_pos() - self.pos)*0.1

        self.pos.x += self.speed.x
        super().update()
    def onHit(self,other):
        other.effect = None
        Center_self = self.rect.center[0]
        CenterOther = other.rect.center[0]

        if isinstance(other,KinematicObject):
            if   math.isclose(Center_self, CenterOther, abs_tol=5):
                pass
    
            elif Center_self > CenterOther:
                other.speed.x = abs(other.speed.x)* -1 
            else: 
                other.speed.x = abs(other.speed.x)
            limit = other.Base_speed
            other.speed += (self.speed.x*0.5,0)
            other.speed.y = -abs(other.speed.y)
            other.speed.x = max(-limit, min(limit, other.speed.x))
            other.speed.y = min(other.speed.y, -abs(other.speed.x) * math.tan(math.radians(20)))
            other.speed.scale_to_length(other.Base_speed)
        other.colour = (0,255,0)
        
        
class Breakable(GameObject):
    Breakables = []
    def __init__(self, pos=(100, 100), size=(100, 100), colour=(0, 255, 0)):
        super().__init__(pos, size, colour)
        self.alive = True
        cls = type(self)
        if "image" not in cls.__dict__:  
            path = os.path.join(os.path.dirname(__file__), "Brick.png")
            cls.image = pygame.image.load(path).convert_alpha()
            cls.image = pygame.transform.scale(cls.image,(100,100))
        cls.Breakables.append(self)
    def draw(self):
        GameObject.screen.blit(self.image, self.rect)
    def onHit(self, other):
        self.alive = False
    def __repr__(self):
        return (f"Breakable(self, {self.pos}, {(self.rect.width,self.rect.height)}, {self.colour})")

class TougherBrick(Breakable):
    def __init__(self, pos=(100, 100), size=(100, 100), colour=(0, 255, 0)):
        super().__init__(pos, size, colour)
        self.health = 2
        self.image = pygame.transform.grayscale(self.image)
        self.image.fill((80, 80, 255), special_flags=pygame.BLEND_RGB_MULT)
    def onHit(self, other):
        self.health -= 1
        print(f"health: {self.health}")
        if self.health <= 0:
            self.alive = False
class SuperBrick(TougherBrick):
    def __init__(self, pos=(100, 100), size=(100, 100), colour=(0, 255, 0)):
        super().__init__(pos, size, colour)
        self.image.fill((255,80,80),special_flags=pygame.BLEND_RGB_MULT)
        self.health = 3
    def onHit(self, other):
        super().onHit(other)
        other.colour = (255,0,0)

        turn = random.choice([(1,1),(-1,1),(0,2)])
        other.speed = pygame.Vector2(turn).normalize() * other.Base_speed*2


class WeirdBrick(TougherBrick):
    def __init__(self, pos=(100, 100), size=(100, 100), colour=(0, 255, 0)):
        super().__init__(pos, size, colour)
        self.image.fill((80,255,80),special_flags=pygame.BLEND_RGB_MULT)

    def Special_effect(self, other):
        if other.rect.bottom <= self.rect.top:
            return None  # hit from above, so just bounce normally

        turn = random.choice([-2, 2])  # curve one way or the other
        print("Curve", turn)
        other.speed = pygame.Vector2(0, other.speed.length())  # straight down

        def inner():
            other.speed.rotate_ip(turn)

        return inner
    def onHit(self, other):
        super().onHit(other)
        other.colour = (0,0,255)
        other.effect = self.Special_effect(other)
        other.effect_time = 30
class WeirderBrick(WeirdBrick):
    def __init__(self, pos=(100, 100), size=(100, 100), colour=(0, 255, 0)):
        super().__init__(pos, size, colour)
        self.image = pygame.transform.grayscale(self.image)
        self.image.fill((255,255,255),special_flags=pygame.BLEND_RGB_MULT)
    def Special_effect(self, other):
        t = 0
        def inner():
            nonlocal t
            t += 1
            speed = other.speed.length()
            angle = 75 * math.sin(t * 0.1)      # swings -60 to +60 degrees
            other.speed = pygame.Vector2(0, speed).rotate(angle)
        return inner
class SuperDuperBrick(WeirdBrick):
    def Special_effect(self, other):

        turn = random.choice([(1,1),(-1,1),(0,2)])
        other.speed = pygame.Vector2(0,0)
        def inner():
            other.speed += pygame.Vector2(turn)*0.25
        return inner
class ComboBrick(WeirdBrick):
    def Special_effect(self, other):
        other.speed.scale_to_length(other.Base_speed * 2)  # speed up
        return super().Special_effect(other) 
    
