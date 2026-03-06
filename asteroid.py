from circleshape import *
from constants import *
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):

        self.position += (self.velocity * dt)

    def split(self):
        pygame.sprite.Sprite.kill(self)
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return "this was a small asteroid and we're done"
        
        else:
            
            log_event("asteroid_split")
            
            angle = random.uniform(20, 50)
            direction1 = self.velocity.rotate(angle)
            direction2 = self.velocity.rotate(0 - angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            child1 = Asteroid(self.position[0], self.position[1], new_radius)
            child2 = Asteroid(self.position[0], self.position[1], new_radius)

            child1.velocity = direction1 * 1.2
            child2.velocity = direction2 * 1.2