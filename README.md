# 🐢 Turtle Pong

**Turtle Pong** is a classic ping pong (Pong) game built using Python's built-in **turtle** graphics module.  
It features both **single-player** and **multiplayer** modes, animated gameplay, sound effects, and dynamic difficulty scaling.

---

## 🎮 Features

- **Two Game Modes**
  - *Single Player:* Play against an automated paddle.
  - *Multiplayer:* Two-player mode using keyboard controls.
- **Dynamic Gameplay**
  - The ball changes color after each score.
  - Game speed increases over time with each paddle hit.
  - Paddle speed increases slightly after each round.
- **Pause Functionality**
  - Press the **spacebar** to pause or resume the game.
- **Score Tracking**
  - The scoreboard automatically updates after each goal.
- **Sound Effects**
  - Ball hits are accompanied by a sound effect (`hit.wav`).

---

## 🧱 Project Structure

```
TurtlePong/
│
├── main.py           # Main game loop and event handling
├── paddle.py         # Paddle class definition
├── ball.py           # Ball class definition
├── scoreboard.py     # Score display and updates
├── constants.py      # Configuration constants (positions, speeds, fonts, etc.)
└── hit.wav           # Sound file for paddle hit
```

---

## ⚙️ Requirements

- **Python 3.14**  
- **Windows OS** (due to `winsound` dependency)  
  > If you're on Linux or macOS, you can replace `winsound` with another sound library (e.g., `playsound` or `pygame.mixer`).

No external dependencies are required — the game runs purely on the built-in **turtle** and **winsound** modules.

---

## ▶️ How to Run

1. **Clone or download** the repository:
   ```bash
   git clone https://github.com/albertkofi/turtle-pong.git
   cd TurtlePong
   ```

2. **Ensure** all the project files are in the same directory:
   - `main.py`
   - `ball.py`
   - `paddle.py`
   - `scoreboard.py`
   - `constants.py`
   - `hit.wav`

3. **Run the game**:
   ```bash
   python main.py
   ```

4. **Select a game mode** when prompted:
   - Type **1** → Single Player
   - Type **2** → Multiplayer

---

## 🕹️ Controls

| Action | Player | Key |
|--------|---------|-----|
| Move Up | Left Paddle | `W` |
| Move Down | Left Paddle | `S` |
| Move Up | Right Paddle | `↑` (Up Arrow) |
| Move Down | Right Paddle | `↓` (Down Arrow) |
| Pause / Resume | Both | `Spacebar` |

---

## 💡 Gameplay Notes

- The ball rebounds off walls and paddles with consistent speed.
- After every 25 successful paddle hits, the game’s speed slightly increases.
- In single-player mode, the left paddle automatically follows the ball.
- Each goal resets the ball to the center and increases paddle speed.

---

## 📄 License

This project is released under the **MIT License**.  
You are free to modify and distribute it for educational or personal use.

---

## 👨‍💻 Author

**Albert Appiah**
