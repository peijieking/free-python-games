"""Flappy Game Configuration

This file contains all game configuration parameters and difficulty settings.
"""

class Difficulty:
    """Difficulty levels with corresponding parameters."""
    def __init__(self, speed, spawn_rate, gravity, obstacle_size, jump_force):
        self.speed = speed          # Obstacle movement speed
        self.spawn_rate = spawn_rate # Obstacle spawn rate (lower = more frequent)
        self.gravity = gravity      # Bird gravity
        self.obstacle_size = obstacle_size # Obstacle size
        self.jump_force = jump_force # Base jump force

# Define difficulty levels
EASY = Difficulty(
    speed=2,
    spawn_rate=15,
    gravity=3,
    obstacle_size=15,
    jump_force=25
)

MEDIUM = Difficulty(
    speed=3,
    spawn_rate=10,
    gravity=5,
    obstacle_size=20,
    jump_force=30
)

HARD = Difficulty(
    speed=4,
    spawn_rate=7,
    gravity=7,
    obstacle_size=25,
    jump_force=35
)

# Dynamic difficulty progression settings
DIFFICULTY_STEP_SCORE = 15
MAX_DIFFICULTY_LEVELS = 3
DIFFICULTY_SPEED_MULTIPLIER = 1.2
DIFFICULTY_SPAWN_MULTIPLIER = 0.85

# Health settings
INITIAL_LIVES = 3
MAX_LIVES = 5
LIFE_REWARD_SCORE = 20

# Scoring settings
BASE_SCORE = 1
COMBO_THRESHOLD = 5
COMBO_BONUS = 2

# Game timing
GAME_UPDATE_DELAY = 50  # ms
