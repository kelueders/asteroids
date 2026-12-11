from pathlib import Path
from constants import *

class HighScore:
    def __init__(self):
        # Keep the file next to the code, no matter where the game is run from
        self.path = Path(__file__).parent / HIGH_SCORE_FILE
        self.value = self.load()
        self.is_new = False     # True if the last game set a new high score

    def load(self):
        try:
            return int(self.path.read_text())
        except (FileNotFoundError, ValueError):
            # No high score saved yet, or the file doesn't contain a number
            return 0

    def submit(self, score):
        self.is_new = score > self.value
        if self.is_new:
            self.value = score
            self.path.write_text(str(score))
