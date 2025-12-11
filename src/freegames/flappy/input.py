"""Flappy Bird Input Handling."""
from turtle import onscreenclick, onkey, listen
import time

def tap_start(x, y, state):
    """Handle jump start on mouse click."""
    if state.alive and state.game_started and not state.game_over:
        state.jump_start_time = time.time()

def tap_end(x, y, state):
    """Handle jump end on mouse release with variable height."""
    if state.alive and state.game_started and not state.game_over and state.jump_start_time:
        jump_duration = time.time() - state.jump_start_time
        jump_height = 25 if jump_duration <= 0.3 else 40
        state.bird.y += jump_height
        state.jump_start_time = None

def space_press(state):
    """Handle spacebar press for jump."""
    if state.alive and state.game_started and not state.game_over:
        state.jump_start_time = time.time()

def space_release(state):
    """Handle spacebar release for variable jump height."""
    if state.alive and state.game_started and not state.game_over and state.jump_start_time:
        jump_duration = time.time() - state.jump_start_time
        jump_height = 25 if jump_duration <= 0.3 else 40
        state.bird.y += jump_height
        state.jump_start_time = None

def setup_input_handlers(state, tap_callback, space_callback):
    """Setup all input handlers."""
    # Mouse handlers
    def mouse_click(x, y):
        tap_start(x, y, state)
        # Auto release after max duration
        def auto_release():
            if state.jump_start_time:
                space_release(state)
        from turtle import ontimer
        ontimer(auto_release, 300)
    
    onscreenclick(mouse_click)
    
    # Keyboard handlers
    def on_space_press():
        space_press(state)
    
    def on_space_release():
        space_release(state)
    
    from turtle import onkeyrelease
    onkey(on_space_press, 'space')
    onkeyrelease(on_space_release, 'space')
    listen()
