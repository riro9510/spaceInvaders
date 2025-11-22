
import arcade
from .constants import *
from .player import Player
from .enemies import AlienFleet
from .barriers import BarrierManager


class SpaceInvaders(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(BACKGROUND_COLOR)

        self.player_list = arcade.SpriteList()

        self.player = None
        self.alien_fleet = None
        self.barrier_manager = None
        self.game_state = "PLAYING"
        self.score = 0
        self.lives = 3
        self.sound_shoot = None

        self.left_pressed = False
        self.right_pressed = False

    def setup(self):
        self.player = Player()
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player)

        self.alien_fleet = AlienFleet()
        self.barrier_manager = BarrierManager()

        self.left_pressed = False
        self.right_pressed = False

        try:
            self.sound_shoot = arcade.load_sound(SOUND_SHOOT)
        except Exception:
            print("Asset of sound was not found. Continuing without sound.")

    def on_draw(self):
        self.clear()

        self.alien_fleet.bombs.draw()
        self.player_list.draw()         
        self.player.lasers.draw()       
        self.alien_fleet.aliens.draw() 
        self.barrier_manager.draw()   

        arcade.draw_text(f"Score: {self.score}", 10, SCREEN_HEIGHT - 30,
                         arcade.color.WHITE, 18)
        arcade.draw_text(f"Lives: {self.lives}", SCREEN_WIDTH - 120, SCREEN_HEIGHT - 30,
                         arcade.color.WHITE, 18)

        if self.game_state == "GAME_OVER":
            arcade.draw_text("GAME OVER", SCREEN_WIDTH // 2 - 140, SCREEN_HEIGHT // 2,
                             arcade.color.RED, 54, bold=True)

    def on_update(self, delta_time):
        if self.game_state != "PLAYING":
            return

        if self.left_pressed and not self.right_pressed:
            self.player.center_x -= PLAYER_SPEED
        elif self.right_pressed and not self.left_pressed:
            self.player.center_x += PLAYER_SPEED
        self.player.center_x = max(PLAYER_WIDTH // 2,
                                 min(SCREEN_WIDTH - PLAYER_WIDTH // 2, self.player.center_x))

        self.alien_fleet.bombs.update()
        self.player.lasers.update()
        self.alien_fleet.update(delta_time)


        lasers_hit = self.barrier_manager.check_collisions(self.player.lasers)
        for laser in lasers_hit:
            laser.remove_from_sprite_lists()

        for laser in self.player.lasers:
            aliens_hit = arcade.check_for_collision_with_list(laser, self.alien_fleet.aliens)
            for alien in aliens_hit:
                alien.remove_from_sprite_lists()
                laser.remove_from_sprite_lists()
                self.score += 10


    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.left_pressed = True
        elif key == arcade.key.RIGHT:
            self.right_pressed = True
        elif key == arcade.key.SPACE:
            self.player.shoot()
            if self.sound_shoot:
                arcade.play_sound(self.sound_shoot)
        elif key == arcade.key.S:
            self.save_game()
        elif key == arcade.key.L:
            self.load_game()

    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.left_pressed = False
        elif key == arcade.key.RIGHT:
            self.right_pressed = False

    
    def save_game(self):
        data = {
            "score": self.score,
            "lives": self.lives,
            "player_x": self.player.center_x,
            "player_lasers": len(self.player.lasers), 
        }
        with open("savegame.json", "w") as f:
            import json
            json.dump(data, f)
        print("Juego guardado! (Score:", self.score, "- Posición:", self.player.center_x, ")")

    def load_game(self):
        try:
            with open("savegame.json", "r") as f:
                import json
                data = json.load(f)

                self.score = data.get("score", 0)
                self.lives = data.get("lives", 3)
                self.player.center_x = data.get("player_x", SCREEN_WIDTH // 2)

                self.player.lasers = arcade.SpriteList()

                print(f"Partida cargada → Score: {self.score} | Vidas: {self.lives} | Posición X: {self.player.center_x:.0f}")
        except Exception as e:
            print("No se pudo cargar la partida.")