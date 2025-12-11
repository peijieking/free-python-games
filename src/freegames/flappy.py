"""Flappy Bird Enhanced - With difficulty levels, lives, scoring system, and more!"""

from random import randrange
from turtle import *
from freegames import vector
import time

from freegames.flappy.core import GameState, get_params, inside, draw_game, calculate_rating
from freegames.flappy.difficulty import show_difficulty_menu, handle_difficulty_select, check_difficulty_progression, check_life_reward, setup_difficulty_keyboard
from freegames.flappy.input import setup_input_handlers
from freegames.flappy.scoring import update_score, reset_combo
from freegames.flappy.menu import show_game_over_menu, handle_menu_click

state = GameState()

def handle_click(x, y):
    """Handle all mouse click events."""
    if not state.game_started and not state.game_over:
        handle_difficulty_select(state, x, y)
    elif state.game_over:
        handle_menu_click(state, x, y)
    
def move():
    """Main game loop."""
    if state.game_started and not state.game_over and state.alive:
        # Update elapsed time
        state.elapsed_time = time.time() - state.start_time
        
        params = get_params(state)
        
        # Apply gravity
        state.bird.y -= params["gravity"]
        
        # Move pipes
        passed_pipe = False
        for ball in state.balls:
            ball.x -= params["speed"]
            # Check if bird passed the pipe
            if ball.x < state.bird.x and ball.x + params["speed"] >= state.bird.x:
                passed_pipe = True
        
        # Update score and combo
        if passed_pipe:
            update_score(state, passed_pipe)
            prev_level = state.current_dynamic_level
            check_difficulty_progression(state)
            if state.current_dynamic_level > prev_level:
                draw_game(state)
            check_life_reward(state)
        
        # Generate new pipes
        if randrange(params["pipe_freq"]) == 0:
            y = randrange(-199, 199)
            ball = vector(199, y)
            state.balls.append(ball)
        
        # Remove off-screen pipes
        while len(state.balls) > 0 and not inside(state.balls[0]):
            state.balls.pop(0)
        
        # Check bird bounds
        if not inside(state.bird):
            state.lives -= 1
            reset_combo(state)
            if state.lives > 0:
                state.bird.x = 0
                state.bird.y = 0
            else:
                state.alive = False
                state.game_over = True
                show_game_over_menu(state)
        
        # Check collisions
        for ball in state.balls:
            if abs(ball - state.bird) < params["pipe_size"] / 2 + 5:
                state.lives -= 1
                reset_combo(state)
                if state.lives > 0:
                    state.balls.remove(ball)
                    state.bird.x = 0
                    state.bird.y = 0
                else:
                    state.alive = False
                    state.game_over = True
                    show_game_over_menu(state)
                    break
        
        if state.alive:
            draw_game(state)
    elif not state.game_started and not state.game_over:
        show_difficulty_menu()
    
    ontimer(move, 50)

# Setup game window
setup(420, 420, 370, 0)
hideturtle()
up()
tracer(False)

# Setup input handlers
onscreenclick(handle_click)
setup_input_handlers(state, handle_click, None)
setup_difficulty_keyboard(state)

# Start game with menu
show_difficulty_menu()
move()
done()
