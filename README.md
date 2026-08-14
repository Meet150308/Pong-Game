# 🎮 Pong Game

A simple two-player Pong game built using **Python** and **Pygame** as part of my **InternPe Week 5 & 6 internship task**.

## About the Project

This project is a basic implementation of the classic Pong game. Two players control paddles on opposite sides of the screen and try to score points by getting the ball past their opponent's paddle.

The first player to reach **5 points** wins the game.

## Features

* Two-player gameplay
* Smooth paddle movement
* Ball movement and wall collision
* Paddle-ball collision detection
* Score tracking
* First-to-5 winning system
* Winner screen
* Restart functionality
* Simple colored game interface
* 60 FPS game loop

## Controls

| Player       | Move Up | Move Down |
| ------------ | ------- | --------- |
| Left Player  | `W`     | `S`       |
| Right Player | `↑`     | `↓`       |

### Other Controls

* `R` → Restart the game after a player wins
* Close the game window → Exit the game

## Technologies Used

* **Python**
* **Pygame**

## Project Structure


Pong-Game/
│
├── venv/
├── main.py
├── requirements.txt
└── README.md


## Installation

### 1. Clone the repository

```bash
git clone <https://github.com/Meet150308/Pong-Game>
```

### 2. Open the project

```bash
cd Pong-Game
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

##  Run the Game

Run the following command:

```bash
python main.py
```

The Pong game window will open and you can start playing.

## Game Rules

* Each player controls one paddle.
* The ball bounces off the top and bottom walls.
* Hitting the opponent's side gives the other player one point.
* The ball returns to the center after each point.
* The first player to reach **5 points** wins.
* Press `R` after the game ends to start a new match.

## What I Learned

While building this project, I practiced:

* Python programming
* Pygame fundamentals
* Game loops
* Keyboard event handling
* Collision detection
* Object movement
* Score management
* Basic game state management

## 👨Internship Task

This project was created as part of the **InternPe Week 5 & 6 internship task**:

> Make a Pong Game with Python.

## License

This project is created for learning and internship purposes.

