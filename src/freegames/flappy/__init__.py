"""Enhanced Flappy Bird Game Package."""

from .core import GameState, get_params, inside, draw_game, calculate_rating
from .difficulty import show_difficulty_menu, handle_difficulty_select, start_game, check_difficulty_progression, check_life_reward
from .input import setup_input_handlers
from .scoring import update_score, reset_combo
from .menu import show_game_over_menu, handle_menu_click

__all__ = [
    'GameState', 'get_params', 'inside', 'draw_game', 'calculate_rating',
    'show_difficulty_menu', 'handle_difficulty_select', 'start_game',
    'check_difficulty_progression', 'check_life_reward',
    'setup_input_handlers',
    'update_score', 'reset_combo',
    'show_game_over_menu', 'handle_menu_click',
]
