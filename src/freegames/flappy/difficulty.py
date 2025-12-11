"""Flappy Bird Difficulty System."""
from turtle import write, clear, update, goto, penup, fillcolor, begin_fill, setx, sety, end_fill, pencolor, listen, onkeypress
import time

def handle_keyboard_difficulty(state, key):
    """Handle keyboard difficulty selection."""
    if not state.game_started and not state.game_over:
        if key == '1':
            state.difficulty = 1
            start_game(state)
        elif key == '2':
            state.difficulty = 2
            start_game(state)
        elif key == '3':
            state.difficulty = 3
            start_game(state)

def setup_difficulty_keyboard(state):
    """Setup keyboard listeners for difficulty selection."""
    listen()
    onkeypress(lambda: handle_keyboard_difficulty(state, '1'), '1')
    onkeypress(lambda: handle_keyboard_difficulty(state, '2'), '2')
    onkeypress(lambda: handle_keyboard_difficulty(state, '3'), '3')

def show_difficulty_menu():
    """Show difficulty selection menu."""
    clear()
    
    # Main title
    goto(0, 100)
    write("FLAPPY BIRD", align="center", font=('Courier', 20, 'bold'))
    
    # Subtitle
    goto(0, 50)
    write("Select Difficulty:", align="center", font=('Courier', 14, 'normal'))
    
    # Difficulty options
    goto(0, 20)
    write("1 - Easy (Slow pipes, generous jump)", align="center", font=('Courier', 12, 'normal'))
    
    goto(0, -20)
    write("2 - Medium (Classic experience)", align="center", font=('Courier', 12, 'normal'))
    
    goto(0, -60)
    write("3 - Hard (Fast pipes, challenging jump)", align="center", font=('Courier', 12, 'normal'))

    goto(0, -100)
    write("Press 1, 2, 3 or click to select", align="center", font=('Courier', 10, 'normal'))
    
    update()

def handle_difficulty_select(state, x, y):
    """Handle difficulty selection click."""
    if not state.game_started and not state.game_over:
        if -100 < x < 100:
            if 10 < y < 30:  # Easy (matches text at y=20)
                state.difficulty = 1
                start_game(state)
            elif -30 < y < -10:  # Medium (matches text at y=-20)
                state.difficulty = 2
                start_game(state)
            elif -70 < y < -50:  # Hard (matches text at y=-60)
                state.difficulty = 3
                start_game(state)

def start_game(state):
    """Start the game with selected difficulty."""
    state.game_started = True
    state.alive = True
    state.game_over = False
    state.start_time = time.time()
    state.score = 0
    state.lives = 3
    state.combo = 0
    state.current_dynamic_level = 1
    state.balls.clear()
    state.bird.x = 0
    state.bird.y = 0

def check_difficulty_progression(state):
    """Check if difficulty should be increased."""
    new_level = min(3, state.score // 15 + 1)
    if new_level > state.current_dynamic_level:
        state.current_dynamic_level = new_level
        show_difficulty_increase()

def show_difficulty_increase():
    """Show difficulty increase notification."""
    # Overlay notification without clearing entire screen
    penup()
    goto(0, 0)
    # Draw a semi-transparent background
    fillcolor('white')
    begin_fill()
    setx(-80)
    sety(20)
    setx(80)
    sety(-20)
    setx(-80)
    end_fill()
    # Write text on top
    pencolor('black')
    goto(0, 0)
    write("难度提升！", align="center", font=('Courier', 16, 'bold'))
    update()
    time.sleep(0.5)

def check_life_reward(state):
    """Check if player should receive extra life."""
    if state.score > 0 and state.score % 20 == 0 and state.lives < state.max_lives:
        state.lives += 1
