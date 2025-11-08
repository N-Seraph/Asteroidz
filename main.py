import pygame

from pygame.locals import *

from constants import *

from logger import log_state

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print("Starting Asteroids!")
    print("Screen width: 1280")
    print("Screen height: 720")

    timer = pygame.time.Clock()
    dt = 0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, "black")
        pygame.display.flip()
        dt = timer.tick(60) / 1000
        #print(f"dt: {dt:.4f}")


if __name__ == "__main__":
    main()
