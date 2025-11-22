import arcade
from .constants import *

class BarrierBlock(arcade.Sprite):
    def __init__(self, x, y, health=3):
        color = (0, 255, 0) if health == 3 else (255, 255, 0) if health == 2 else (255, 0, 0)
        texture = arcade.make_soft_square_texture(10, color, outer_alpha=255)
        super().__init__(texture) 

        self.center_x = x
        self.center_y = y
        self.health = health
        
    def hit(self):
        self.health -= 1
        if self.health <= 0:
            self.kill()
            return True

        new_color = (0, 255, 0) if self.health == 3 else (255, 255, 0) if self.health == 2 else (255, 0, 0)
        self.texture = arcade.make_soft_square_texture(10, new_color, outer_alpha=255)
        return False
class Barrier:
    def __init__(self, center_x, center_y):
        self.blocks = arcade.SpriteList()
        self.create_barrier(center_x, center_y)
        
    def create_barrier(self, center_x, center_y):
        pattern = [
            "  XXX  ",
            " XXXXX ",
            "XXXXXXX",
            "XXXXXXX",
            "X     X"
        ]
        
        start_x = center_x - (len(pattern[0]) * 10) // 2
        start_y = center_y
        
        for row, line in enumerate(pattern):
            for col, char in enumerate(line):
                if char == 'X':
                    x = start_x + col * 10
                    y = start_y - row * 10
                    block = BarrierBlock(x, y)
                    self.blocks.append(block)
    
    def draw(self):
        self.blocks.draw()
        
    def check_collisions(self, projectiles):
        """Verifica colisiones con proyectiles y retorna lista de proyectiles a remover"""
        projectiles_to_remove = []
        
        for projectile in projectiles:
            blocks_hit = arcade.check_for_collision_with_list(projectile, self.blocks)
            for block in blocks_hit:
                block.hit()
                projectiles_to_remove.append(projectile)
                break 
        
        return projectiles_to_remove

class BarrierManager:
    def __init__(self):
        self.barriers = []
        self.create_barriers()
        
    def create_barriers(self):
        positions = [
            SCREEN_WIDTH * 0.2,
            SCREEN_WIDTH * 0.4,
            SCREEN_WIDTH * 0.6,
            SCREEN_WIDTH * 0.8
        ]
        
        for pos in positions:
            barrier = Barrier(pos, 150)
            self.barriers.append(barrier)
    
    def draw(self):
        for barrier in self.barriers:
            barrier.draw()
            
    def check_collisions(self, projectiles):
        """Verifica colisiones para todas las barreras"""
        projectiles_to_remove = []
        
        for barrier in self.barriers:
            hit_projectiles = barrier.check_collisions(projectiles)
            projectiles_to_remove.extend(hit_projectiles)
            
        return projectiles_to_remove