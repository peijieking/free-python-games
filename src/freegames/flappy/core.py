"""Flappy Bird Core Game Logic."""
from random import randrange
from turtle import update, clear, goto, dot, write
from freegames import vector
import time

class GameState:
    """Main game state container."""
    def __init__(self):
        self.difficulty = 1  # 1=简单, 2=中等, 3=困难
        self.current_dynamic_level = 1
        self.bird = vector(0, 0)
        self.balls = []
        self.score = 0
        self.high_score = 0
        self.lives = 3
        self.max_lives = 5
        self.alive = True
        self.game_started = False
        self.game_over = False
        self.combo = 0
        self.max_combo = 0
        self.start_time = 0
        self.elapsed_time = 0
        self.last_pipe_time = 0
        self.jump_start_time = None
        
        # Difficulty parameters
        self.difficulty_params = {
            1: {"speed": 2, "pipe_freq": 15, "gravity": 3, "pipe_size": 15},
            2: {"speed": 3, "pipe_freq": 10, "gravity": 5, "pipe_size": 20},
            3: {"speed": 4, "pipe_freq": 7, "gravity": 7, "pipe_size": 25},
        }

def get_params(state):
    """Get current difficulty parameters with dynamic scaling."""
    base_params = state.difficulty_params[state.difficulty]
    dynamic_scale = 1 + (state.current_dynamic_level - 1) * 0.2
    return {
        "speed": base_params["speed"] * dynamic_scale,
        "pipe_freq": max(5, int(base_params["pipe_freq"] / dynamic_scale)),
        "gravity": base_params["gravity"] * dynamic_scale,
        "pipe_size": base_params["pipe_size"] * dynamic_scale,
    }

def inside(point):
    """Return True if point on screen."""
    return -200 < point.x < 200 and -200 < point.y < 200

def draw_ui(state):
    """Draw game UI elements."""
    # Draw score
    goto(-190, 180)
    write(f"Score: {state.score}", align="left", font=('Courier', 12, 'normal'))
    
    # Draw lives
    goto(100, 180)
    write(f"Lives: {state.lives}", align="left", font=('Courier', 12, 'normal'))
    
    # Draw combo
    if state.combo > 0:
        goto(-190, 165)
        write(f"Combo: {state.combo}", align="left", font=('Courier', 10, 'normal'))
    
    # Draw time
    goto(0, 180)
    write(f"Time: {state.elapsed_time:.1f}s", align="center", font=('Courier', 12, 'normal'))

def draw_game(state):
    """Draw screen objects."""
    clear()
    
    # Draw bird
    goto(state.bird.x, state.bird.y)
    if state.alive:
        dot(10, 'green')
    else:
        dot(10, 'red')
    
    # Draw pipes
    params = get_params(state)
    for ball in state.balls:
        goto(ball.x, ball.y)
        dot(params["pipe_size"], 'black')
    
    # Draw UI
    if state.game_started and not state.game_over:
        draw_ui(state)
    
    update()

def calculate_rating(score, elapsed_time):
    """Calculate game rating based on score and time."""
    if score >= 80 and elapsed_time >= 60:
        return "S"
    elif score >= 60 and elapsed_time >= 45:
        return "A"
    elif score >= 40 and elapsed_time >= 30:
        return "B"
    elif score >= 20 and elapsed_time >= 15:
        return "C"
    else:
        return "D"
