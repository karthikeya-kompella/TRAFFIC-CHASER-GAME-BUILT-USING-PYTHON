# Traffic Chaser — Car Dodge Game

A 2D arcade game built with Pygame: steer your car left and right to dodge
oncoming traffic for as long as you can. One of my first Python projects.

---

## Features

- Main menu with **Easy / Medium / Hard** difficulty (obstacle speed and spawn rate change)
- Arrow-key controls with screen-edge limits
- Score that increases the longer you survive
- Collision detection with a crash sound and a game-over screen

## Tech Stack

| | |
|---|---|
| Language | Python 3 |
| Game engine | Pygame (graphics, input, sound, game loop) |

## How It Works

The game runs a classic **game loop** many times per second:

1. **Input** — read the arrow keys and move the player's car
2. **Update** — spawn obstacles on a timer, move them down the screen, add to the score
3. **Collision** — compare the player's and each obstacle's rectangles (`Rect.colliderect`)
4. **Draw** — background, cars, score, then `pygame.display.update()`

## Getting Started

```bash
git clone https://github.com/karthikeya-kompella/TRAFFIC-CHASER-GAME-BUILT-USING-PYTHON.git
cd TRAFFIC-CHASER-GAME-BUILT-USING-PYTHON
pip install pygame
```

The game expects these asset files next to the script (not included in the repo):

| File | Used for |
|---|---|
| `car.png` | player car |
| `obstacle.png` | traffic cars |
| `background.jpg` | road background |
| `crash_sound.mp3` | collision sound |

Then run:

```bash
python Untitled-1.py
```

## Controls

| Key | Action |
|---|---|
| ← / → | Move left / right |
| Mouse click | Choose difficulty on the menu |
| `Q` | Quit after game over |

## Ideas for Improvement

- Add the image and sound assets to the repo (or draw shapes as a fallback)
- Rename the script to `main.py`
- Speed up gradually as the score grows; keep a high score

## Author

**Karthikeya Kompella** — [GitHub](https://github.com/karthikeya-kompella) ·
[LinkedIn](https://www.linkedin.com/in/karthikeyakompella/)
