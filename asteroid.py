import pygame
from constants import ASTEROID_KINDS, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_SPAWN_RATE_SECONDS, LINE_WIDTH, ASTEROID_SPLIT_SPEED_MULT
from circleshape import CircleShape
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt
    

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        angle_degrees = random.uniform(20, 50)
        asteroid_1_vector = self.velocity.rotate(angle_degrees)
        asteroid_2_vector = self.velocity.rotate(-angle_degrees)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid_1 = Asteroid(*self.position, new_radius)
        asteroid_2 = Asteroid(*self.position, new_radius)

        asteroid_1.velocity = asteroid_1_vector * ASTEROID_SPLIT_SPEED_MULT
        asteroid_2.velocity = asteroid_2_vector * ASTEROID_SPLIT_SPEED_MULT
