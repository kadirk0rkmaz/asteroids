import circleshape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
import random

class Asteroid(circleshape.CircleShape):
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
        else:
            log_event("asteroid_split")
            rand_deg = random.uniform(20, 50)
            rotated_1 = self.velocity.rotate(rand_deg) 
            rotated_2 = self.velocity.rotate(-rand_deg)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            a_1 = Asteroid(self.position.x, self.position.y, new_radius)
            a_1.velocity = 1.2 * rotated_1
            a_2 = Asteroid(self.position.x, self.position.y, new_radius)
            a_2.velocity = 1.2 * rotated_2
