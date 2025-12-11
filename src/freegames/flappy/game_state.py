"""Flappy Game State Management

Manages all game state data including score, lives, difficulty, etc.
"""
from time import time
from .config import INITIAL_LIVES, MAX_LIVES, LIFE_REWARD_SCORE, COMBO_THRESHOLD, COMBO_BONUS

class GameState:
    """Tracks all game state information."""
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.base_difficulty = difficulty
        self.current_difficulty_level = 1
        self.score = 0
        self.lives = INITIAL_LIVES
        self.combo = 0
        self.max_combo = 0
        self.game_start_time = None
        self.game_over = False
        self.paused = True
        self.difficulty_increased = False
        self.difficulty_increase_time = 0
        
    def start_game(self):
        """Start the game timer."""
        self.game_start_time = time()
        self.paused = False
        
    def add_score(self):
        """Add score with combo bonus."""
        self.score += 1
        self.combo += 1
        
        # Add combo bonus when threshold reached
        if self.combo % COMBO_THRESHOLD == 0:
            self.score += COMBO_BONUS
            
        # Reward extra life
        if self.score % LIFE_REWARD_SCORE == 0 and self.lives < MAX_LIVES:
            self.lives += 1
            
    def reset_combo(self):
        """Reset combo counter when hitting obstacle."""
        if self.combo > self.max_combo:
            self.max_combo = self.combo
        self.combo = 0
        
    def lose_life(self):
        """Lose one life."""
        self.lives -= 1
        self.reset_combo()
        if self.lives <= 0:
            self.game_over = True
            
    def increase_difficulty(self):
        """Increase difficulty level dynamically."""
        if self.current_difficulty_level < MAX_LIVES:
            self.current_difficulty_level += 1
            self.difficulty_increased = True
            self.difficulty_increase_time = time()
            return True
        return False
        
    def get_elapsed_time(self):
        """Get elapsed time since game started."""
        if not self.game_start_time or self.paused:
            return 0
        return time() - self.game_start_time
        
    def get_rating(self):
        """Calculate game rating based on score and time."""
        elapsed = self.get_elapsed_time()
        score = self.score
        
        if score >= 80 and elapsed >= 60:
            return 'S'
        elif score >= 60 and elapsed >= 45:
            return 'A'
        elif score >= 40 and elapsed >= 30:
            return 'B'
        elif score >= 20 and elapsed >= 15:
            return 'C'
        else:
            return 'D'
