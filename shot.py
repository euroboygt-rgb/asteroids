import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, surface):
        pygame.draw.circle(
            surface,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def shoot(self):
        if self.shot_cooldown > 0:
            return

        Shot(self.position.x, self.position.y, self.rotation)

        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

