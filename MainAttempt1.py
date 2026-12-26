import pygame 
import random

    
def main():
    pygame.init()
    player = pygame.Rect(0,0,50,50)
    Screen_width = 800
    Screen_height = 600
    Screen = pygame.display.set_mode((Screen_width,Screen_height))
    screen_rect = Screen.get_rect()
    run = True
    clock = pygame.time.Clock()
    FPS = 60
    speed = 150/FPS * pygame.math.Vector2(1,1)
    Player_coulour = (0,255,0)
    score = 0
    last_change_time = pygame.time.get_ticks()
    direction = 1
    mouse = pygame.mouse
    while run:
        Collision_mouse = CheckCollision(player,mouse.get_pos())
        InScreen = CheckCollision(screen_rect,player.center)
        Screen.fill((0,0,0))
        current_time = pygame.time.get_ticks()
        if not InScreen:
            player.center = screen_rect.center
        if current_time - last_change_time >= 1000:
            speed = speed.rotate(random.uniform(0, 360))
            last_change_time = current_time
        player.move_ip(speed)
        pygame.draw.rect(Screen,Player_coulour,player) 
        mouse_buttons = pygame.mouse.get_pressed()

        font = pygame.font.Font(None, 48)
        text_surface = font.render(f"Score: {score}", True, (255, 255, 255))
        text_rect = text_surface.get_rect()
        Screen.blit(text_surface, text_rect)
        if Collision_mouse:
           for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: 
                    Player_coulour = (0,0,0)
                    score += 1
                    print(score)
        else:
            Player_coulour = (255,0,0)


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        pygame.display.update()
        clock.tick(FPS)


def CheckCollision(self,other):
        Xmatch = False
        Ymatch = False
        if other[0] >= self.topleft[0] and other[0] <= self.topleft[0] + self.width:
            Xmatch = True
        if other[1] >= self.topleft[1] and other[1] <= self.topleft[1] + self.height:
            Ymatch = True
        return Xmatch and Ymatch
if __name__ == "__main__":
    main()
