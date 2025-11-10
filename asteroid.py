from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    def draw(self, screen):
        pygame.draw.circle(screen,(255,255,255),self.position,self.radius,LINE_WIDTH)
    def update(self, dt):
        self.position += (self.velocity * dt)
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        r_ang = random.uniform(20,50)
        vect1 = self.velocity.rotate(r_ang)
        vect2 = self.velocity.rotate(-r_ang)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        ast1 = Asteroid(self.position.x,self.position.y,new_rad)
        ast2 = Asteroid(self.position.x,self.position.y,new_rad)
        ast1.velocity = vect1 * 1.2
        ast2.velocity = vect2 * 1.2


