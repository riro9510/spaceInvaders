import arcade
from .constants import *

class Projectile(arcade.Sprite):
    def __init__(self, x, y, color, speed, direction):
        super().__init__()
        self.center_x = x
        self.center_y = y
        self.color = color
        self.speed = speed
        self.direction = direction
        self.width = PROJECTILE_RADIUS * 2
        self.height = PROJECTILE_RADIUS * 6  

    def update(self, delta_time=None):
        self.center_y += self.speed * self.direction
        if self.top < 0 or self.bottom > SCREEN_HEIGHT:
            self.kill()

    def draw(self):
        arcade.draw_rectangle_filled(
            self.center_x, self.center_y,
            self.width, self.height,
            self.color
        )

class PlayerLaser(Projectile):
    def __init__(self, x, y):
        super().__init__(x, y, PROJECTILE_COLOR, PROJECTILE_SPEED, 1)

class AlienBomb(Projectile):
    def __init__(self, x, y):
        super().__init__(x, y, (255, 255, 0), PROJECTILE_SPEED - 2, -1)