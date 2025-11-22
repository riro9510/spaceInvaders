
import arcade
from .constants import *
from .projectiles import PlayerLaser

class Player(arcade.Sprite):
    def __init__(self):
        texture = arcade.make_soft_square_texture(PLAYER_WIDTH, PLAYER_COLOR, outer_alpha=255)
        super().__init__(texture)

        self.center_x = SCREEN_WIDTH // 2
        self.center_y = 50
        self.speed = PLAYER_SPEED
        self.lasers = arcade.SpriteList()

    def move_left(self):
        self.center_x = max(PLAYER_WIDTH // 2, self.center_x - self.speed)

    def move_right(self):
        self.center_x = min(SCREEN_WIDTH - PLAYER_WIDTH // 2, self.center_x + self.speed)

    def shoot(self):
        laser = PlayerLaser(self.center_x, self.center_y + PLAYER_HEIGHT // 2)
        self.lasers.append(laser)