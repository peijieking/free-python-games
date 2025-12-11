"""Flappy, game inspired by Flappy Bird - Enhanced Edition

Enhanced features:
1. Multiple difficulty levels with dynamic progression
2. Lives system with reward mechanics
3. Advanced scoring with combo bonuses
4. Precise timing and performance rating
5. Dual control modes (space and mouse click)
6. Complete game flow with menus
"""

from random import randrange
from turtle import *
from time import time

from freegames import vector
from freegames.flappy.config import EASY, MEDIUM, HARD, DIFFICULTY_STEP_SCORE
from freegames.flappy.config import DIFFICULTY_SPEED_MULTIPLIER, DIFFICULTY_SPAWN_MULTIPLIER
from freegames.flappy.game_state import GameState

# Game objects
bird = vector(0, 0)
balls = []

# Game state
current_state = None
selected_difficulty = MEDIUM

# Control state
press_start_time = None


def tap(x, y):
    """Move bird up in response to screen tap or space press."""
    global press_start_time
    press_start_time = time()
    jump()


def jump():
    """Handle bird jumping with variable height based on press duration."""
    global press_start_time, current_state
    if not current_state or current_state.paused or current_state.game_over:
        return
    
    # Calculate jump force based on press duration
    if press_start_time:
        press_duration = time() - press_start_time
        press_duration = min(press_duration, 0.5)  # Cap at 0.5 seconds
    else:
        press_duration = 0.1
    
    # Variable jump height
    jump_multiplier = 1 + (press_duration * 2)
    up_force = current_state.difficulty.jump_force * jump_multiplier
    up = vector(0, up_force)
    bird.move(up)
    press_start_time = None


def space_bar():
    """Handle space bar press for jumping."""
    global press_start_time, current_state
    if not press_start_time and current_state and not current_state.paused and not current_state.game_over:
        press_start_time = time()


def space_bar_release():
    """Handle space bar release to trigger jump."""
    jump()


def inside(point):
    """Return True if point on screen."""
    return -200 < point.x < 200 and -200 < point.y < 200


def draw_ui():
    """Draw game UI elements."""
    # Draw score
    goto(-190, 180)
    write(f"Score: {current_state.score}", align='left', font=('Courier', 12, 'normal'))
    
    # Draw lives
    goto(100, 180)
    lives_text = "♥" * current_state.lives
    write(f"Lives: {lives_text}", align='left', font=('Courier', 12, 'normal'))
    
    # Draw combo
    if current_state.combo > 0:
        goto(-190, 165)
        write(f"Combo: {current_state.combo}", align='left', font=('Courier', 10, 'normal'))
    
    # Draw time
    elapsed = current_state.get_elapsed_time()
    goto(100, 165)
    write(f"Time: {elapsed:.1f}s", align='left', font=('Courier', 10, 'normal'))
    
    # Draw difficulty increase message
    if current_state.difficulty_increased:
        time_since_increase = time() - current_state.difficulty_increase_time
        if time_since_increase < 2:
            goto(0, 0)
            write("难度提升！", align='center', font=('Courier', 16, 'bold'))
        else:
            current_state.difficulty_increased = False


def draw_menu():
    """Draw main menu."""
    clear()
    goto(0, 50)
    write("FLAPPY BIRD", align='center', font=('Courier', 20, 'bold'))
    
    goto(0, 0)
    if selected_difficulty is EASY:
        diff_name = "Easy"
    elif selected_difficulty is MEDIUM:
        diff_name = "Medium"
    elif selected_difficulty is HARD:
        diff_name = "Hard"
    else:
        diff_name = "Medium"
    diff_text = f"Current Difficulty: {diff_name}"
    write(diff_text, align='center', font=('Courier', 14, 'normal'))
    
    goto(0, -30)
    write("1 - Easy    2 - Medium    3 - Hard", align='center', font=('Courier', 12, 'normal'))
    
    goto(0, -60)
    write("Press SPACE to Start", align='center', font=('Courier', 14, 'bold'))
    update()


def draw_game_over():
    """Draw game over screen."""
    clear()
    goto(0, 80)
    write("GAME OVER", align='center', font=('Courier', 20, 'bold'))
    
    goto(0, 40)
    write(f"Score: {current_state.score}", align='center', font=('Courier', 16, 'normal'))
    
    goto(0, 20)
    write(f"Max Combo: {current_state.max_combo}", align='center', font=('Courier', 14, 'normal'))
    
    goto(0, 0)
    elapsed = current_state.get_elapsed_time()
    write(f"Time: {elapsed:.1f}s", align='center', font=('Courier', 14, 'normal'))
    
    goto(0, -20)
    rating = current_state.get_rating()
    write(f"Rating: {rating}", align='center', font=('Courier', 16, 'bold'))
    
    goto(0, -60)
    write("SPACE - Play Again    R - Change Difficulty    M - Main Menu", 
          align='center', font=('Courier', 10, 'normal'))
    update()


def draw(alive):
    """Draw screen objects."""
    clear()

    # Draw bird
    goto(bird.x, bird.y)
    if alive:
        dot(10, 'green')
    else:
        dot(10, 'red')

    # Draw obstacles
    for ball in balls:
        goto(ball.x, ball.y)
        dot(current_state.difficulty.obstacle_size, 'black')

    # Draw UI
    draw_ui()
    update()


def reset_game():
    """Reset game to initial state."""
    global bird, balls, current_state
    bird = vector(0, 0)
    balls = []
    current_state = GameState(selected_difficulty)
    return current_state


def change_difficulty(key):
    """Change difficulty level based on key press."""
    global selected_difficulty
    if key == '1':
        selected_difficulty = EASY
    elif key == '2':
        selected_difficulty = MEDIUM
    elif key == '3':
        selected_difficulty = HARD


def handle_key_press(key):
    """Handle keyboard input."""
    global current_state, selected_difficulty
    if not current_state or (current_state.paused and not current_state.game_over):
        if key in ['1', '2', '3']:
            change_difficulty(key)
            draw_menu()
        elif key == 'space':
            current_state = reset_game()
            current_state.start_game()
    elif current_state.game_over:
        if key == 'space':
            current_state = reset_game()
            current_state.start_game()
        elif key == 'r':
            current_state = None
        elif key == 'm':
            current_state = None
            draw_menu()


def move():
    """Update object positions."""
    if not current_state:
        draw_menu()
        ontimer(move, 50)
        return
    
    if current_state.game_over:
        draw_game_over()
        ontimer(move, 50)
        return
    
    if current_state.paused:
        ontimer(move, 50)
        return

    # Apply gravity
    bird.y -= current_state.difficulty.gravity

    # Move obstacles
    obstacle_speed = (current_state.base_difficulty.speed * 
                     (DIFFICULTY_SPEED_MULTIPLIER ** (current_state.current_difficulty_level - 1)))
    for ball in balls:
        ball.x -= obstacle_speed

    # Spawn new obstacles
    spawn_rate = (current_state.base_difficulty.spawn_rate *
                 (DIFFICULTY_SPAWN_MULTIPLIER ** (current_state.current_difficulty_level - 1)))
    if randrange(int(spawn_rate)) == 0:
        y = randrange(-199, 199)
        ball = vector(199, y)
        balls.append(ball)

    # Remove off-screen obstacles and add score
    while len(balls) > 0 and not inside(balls[0]):
        balls.pop(0)
        current_state.add_score()
        
        # Check for difficulty increase
        if current_state.score % DIFFICULTY_STEP_SCORE == 0:
            current_state.increase_difficulty()

    # Check bird bounds
    if not inside(bird):
        current_state.lose_life()
        if current_state.lives > 0:
            bird = vector(0, 0)
        else:
            draw(False)
            return

    # Check collisions
    collision = False
    for ball in balls:
        if abs(ball - bird) < current_state.difficulty.obstacle_size / 2 + 5:
            collision = True
            break
    
    if collision:
        current_state.lose_life()
        if current_state.lives > 0:
            bird = vector(0, 0)
            balls.clear()
        else:
            draw(False)
            return

    draw(True)
    ontimer(move, 50)


def main():
    """Main game setup."""
    setup(420, 420, 370, 0)
    hideturtle()
    up()
    tracer(False)
    
    # Event listeners
    onscreenclick(tap)
    onkeypress(space_bar, 'space')
    onkeyrelease(space_bar_release, 'space')
    onkeypress(lambda: handle_key_press('1'), '1')
    onkeypress(lambda: handle_key_press('2'), '2')
    onkeypress(lambda: handle_key_press('3'), '3')
    onkeypress(lambda: handle_key_press('r'), 'r')
    onkeypress(lambda: handle_key_press('m'), 'm')
    listen()
    
    move()
    done()


if __name__ == '__main__':
    main()
