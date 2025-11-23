# Space Invaders – Python + Arcade

## Overview

This project is a modern recreation of the classic arcade game **Space Invaders**, built from scratch using Python and the Arcade library. The goal was to deepen my understanding of object-oriented programming, game loops, collision detection, sprite management, and real-time input handling while creating a fully playable and polished game.

The player controls a spaceship at the bottom of the screen, moving left and right with the arrow keys and firing lasers with the spacebar. A fleet of aliens moves across the screen, gradually descending. The objective is to destroy all aliens before they reach the bottom or collide with the player. Protective barriers provide temporary cover but degrade with impacts.

Features include:
- Smooth continuous movement
- Visible player and alien projectiles
- Destructible barriers with damage states
- Score and lives tracking
- Save/Load game state (press **S** to save, **L** to load)
- On-screen feedback messages with automatic pause
- Sound effects on shooting

[Software Demo Video](https://www.loom.com/share/cd4021100c894a8eaa1bd74937b3f455)

## Development Environment

- **Programming Language**: Python 3.10+
- **Main Library**: [Arcade 3.3.3](https://api.arcade.academy/) – A modern Python framework for 2D games
- **Development Tools**:
  - Visual Studio Code
  - Git for version control
  - Linux terminal (Ubuntu-based)

The project is fully structured using object-oriented principles: inheritance, encapsulation, composition, and polymorphism. All game entities (`Player`, `Alien`, `Projectile`, `BarrierBlock`) inherit from `arcade.Sprite`, and complex objects like the alien fleet and barriers are built using composition of sprite lists.

## Useful Websites

- [Arcade Documentation](https://api.arcade.academy/)

## Future Work

- Implement a proper **Game Over** state when aliens reach the bottom or the player is hit
- Add multiple player lives with visual indicators and respawn
- Implement alien bomb → player collision
- Add start menu, victory screen, and high score system
- Include background music and more sound effects
- Add increasing difficulty (faster movement, more frequent alien shots)

This project serves as a strong foundation for more complex 2D games and has greatly improved my ability to design clean, maintainable game architecture in Python.