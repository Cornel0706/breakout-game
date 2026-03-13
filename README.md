# 🕹️ Breakout Arcade Game (Python)

A classic 2D arcade game built from scratch using Python's `turtle` module. This project demonstrates advanced **Object-Oriented Programming (OOP)** concepts, real-time collision detection, and modular code structure.

## 🚀 Features

* **Modular Architecture:** Organized into 5 distinct modules (`main`, `ball`, `paddle`, `bricks`, `scoreboard`) for clean, maintainable code.
* **Dynamic Collision Engine:** Custom logic for bouncing physics, paddle interactions, and brick destruction.
* **Responsive Controls:** Smooth paddle movement using keyboard event listeners.
* **Persistent Scoring:** Real-time scoreboard that tracks progress and handles the "Game Over" state.
* **Procedural Wall Generation:** Bricks are generated using nested loops, allowing for easy adjustment of wall density and colors.

## 🛠️ Technical Implementation

* **Class Inheritance:** Leveraged `super().__init__()` to extend the `Turtle` class for game entities.
* **Memory Management:** Implemented logic to remove destroyed brick objects from active memory lists to optimize collision checks.
* **Coordinate Math:** Handled 2D vector reflection by inverting movement increments upon collision.