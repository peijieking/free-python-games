"""Flappy Bird Enhanced Edition - Game Module

This package contains the enhanced Flappy Bird game with multiple difficulty levels,
lives system, advanced scoring, and complete game flow.
"""

from .config import EASY, MEDIUM, HARD
from .game_state import GameState

__all__ = ['EASY', 'MEDIUM', 'HARD', 'GameState']
