import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
shots = pygame.sprite.Group()

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    timer = pygame.time.Clock()
    dt = 0

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return
        
        dt = timer.tick(FPS) / 1000                         #current frame's timestep
        #print(f"dt: {dt:.4f}")                             #frame counter, checks that frames are updating 
        
        updatable.update(dt)                                #update game state

        for asteroid in asteroids:                          #collision logic
            if asteroid.collides_with(player) == True:
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for bullet in shots:
                if bullet.collides_with(asteroid) == True:
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(bullet)
                    pygame.sprite.Sprite.kill(asteroid)

        screen.fill("black")                                #clear screen

        for sprite in drawable:                             #render sprites
            sprite.draw(screen)

        pygame.display.flip()                               #present game

    pygame.quit()



if __name__ == "__main__":
    main()
