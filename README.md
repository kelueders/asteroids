# Asteroids

## Set Up

1. Clone the repository and move into it:

   ```bash
   git clone https://github.com/kelueders/asteroids.git
   cd asteroids
   ```

2. Create a virtual environment:

   ```bash
   python3 -m venv venv
   ```

3. Activate the virtual environment:

   ```bash
   source venv/bin/activate
   ```

4. Install the requirements:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the game (with the virtual environment still active):

   ```bash
   python main.py
   ```

## Controls

| Key | Action |
|---|---|
| `W` | Move forward |
| `S` | Move backward |
| `A` | Turn left |
| `D` | Turn right |
| `Space` | Shoot (hold to keep firing) |
| `R` | Restart after a game over |

Flying off one edge of the screen brings you back on the opposite side.

## Scoring

Smaller asteroids are worth more points:

| Asteroid | Points |
|---|---|
| Large | 20 |
| Medium | 50 |
| Small | 100 |

Shooting a large or medium asteroid splits it into two smaller ones. Small asteroids are destroyed. The game ends when an asteroid hits your ship.

Your high score is saved in `highscore.txt` in the project folder. Delete that file to reset it.
