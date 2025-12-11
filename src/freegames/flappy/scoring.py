"""Flappy Bird Scoring System."""

def update_score(state, passed_pipe):
    """Update score when passing a pipe."""
    if passed_pipe:
        state.combo += 1
        state.score += 1
        
        # Add combo bonus
        if state.combo >= 5:
            bonus = (state.combo // 5) * 2
            state.score += bonus
    
def reset_combo(state):
    """Reset combo when hitting a pipe."""
    if state.combo > state.max_combo:
        state.max_combo = state.combo
    state.combo = 0

def check_high_score(state):
    """Update high score if current score is higher."""
    if state.score > state.high_score:
        state.high_score = state.score
