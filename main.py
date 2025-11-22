
from game.core import SpaceInvaders
import arcade

def main():
    game = SpaceInvaders()
    game.setup()
    arcade.run()

if __name__ == "__main__":
    main()