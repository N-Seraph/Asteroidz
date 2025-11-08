import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from logger import log_state
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    timer = pygame.time.Clock()
    dt = 0

    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    Player.containers = (updatables, drawables)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return
        
        dt = timer.tick(FPS) / 1000     #current frame's timestep
        #print(f"dt: {dt:.4f}")         #frame counter, checks that frames are updating 
        
        updatables.update(dt)           #update game state
        screen.fill("black")            #clear screen
        for sprite in drawables:
            sprite.draw(screen)         #render sprites
        pygame.display.flip()           #present game

    pygame.quit()



if __name__ == "__main__":
    main()
