"""Flappy Bird Menu System."""
from turtle import clear, write, update, goto
from freegames.flappy.difficulty import start_game, show_difficulty_menu
from freegames.flappy.core import calculate_rating

def show_game_over_menu(state):
    """Show game over menu with statistics."""
    clear()
    rating = calculate_rating(state.score, state.elapsed_time)
    
    # Title
    goto(0, 120)
    write("GAME OVER", align="center", font=('Courier', 20, 'bold'))
    
    # Statistics
    goto(0, 70)
    write(f"Score: {state.score}", align="center", font=('Courier', 14, 'normal'))
    
    goto(0, 45)
    write(f"Time: {state.elapsed_time:.1f}s", align="center", font=('Courier', 14, 'normal'))
    
    goto(0, 20)
    write(f"Rating: {rating}", align="center", font=('Courier', 14, 'normal'))
    
    goto(0, -5)
    write(f"Max Combo: {state.max_combo}", align="center", font=('Courier', 12, 'normal'))
    
    # Menu options
    goto(0, -50)
    write("1 - Play Again", align="center", font=('Courier', 12, 'normal'))
    
    goto(0, -80)
    write("2 - Change Difficulty", align="center", font=('Courier', 12, 'normal'))
    
    goto(0, -110)
    write("3 - Main Menu", align="center", font=('Courier', 12, 'normal'))
    
    update()

def handle_menu_click(state, x, y):
    """Handle menu click events."""
    if state.game_over:
        if -100 < x < 100:
            if -30 < y < -70:  # Play Again
                start_game(state)
            elif -60 < y < -100:  # Change Difficulty
                state.game_over = False
                state.game_started = False
                show_difficulty_menu()
            elif -90 < y < -130:  # Main Menu
                state.game_over = False
                state.game_started = False
                show_difficulty_menu()
