import arcade
import random
from .constants import *
from .projectiles import AlienBomb

class Alien(arcade.Sprite):
    def __init__(self, x, y):
        texture = arcade.make_soft_square_texture(ENEMY_SIZE, ENEMY_COLOR, outer_alpha=255)
        super().__init__(texture)
        self.center_x = x
        self.center_y = y
        
    
    def should_shoot(self):
        return random.random() < 0.001  
    
    def shoot(self):
        return AlienBomb(self.center_x, self.center_y - self.height // 2)

class AlienFleet:
    def __init__(self):
        self.aliens = arcade.SpriteList()
        self.bombs = arcade.SpriteList()
        self.move_direction = 1
        self.drop_down_timer = 0
        self.move_speed = 30 
        self.create_fleet()

    def create_fleet(self):
        for row in range(5):
            for col in range(11):
                x = 80 + col * 55
                y = SCREEN_HEIGHT - 80 - row * 50
                alien = Alien(x, y)
                self.aliens.append(alien)

    def update(self, delta_time):
        self.drop_down_timer += delta_time
        if self.drop_down_timer > 1.0:
            self.drop_down_timer = 0


            for alien in self.aliens:
                alien.center_x += self.move_speed * self.move_direction

            for alien in self.aliens:
                if alien.right >= SCREEN_WIDTH or alien.left <= 0:
                    self.move_direction *= -1
                    for a in self.aliens:
                        a.center_y -= 30 
                    break

            for alien in self.aliens:                  
                if alien.should_shoot():
                    bomb = alien.shoot()    
                    self.bombs.append(bomb)