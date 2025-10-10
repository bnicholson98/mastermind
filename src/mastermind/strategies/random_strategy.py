"""Random guessing strategy (Easy difficulty)."""

import random
from typing import List

from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code, CodeGenerator
from mastermind.strategies.base import GuessingStrategy


class RandomStrategy(GuessingStrategy):
    """Random guessing strategy - picks random valid codes.
    
    This is the easiest difficulty level. Makes completely random guesses
    without learning from previous feedback.
    """
    
    def __init__(self, settings: GameSettings):
        """Initialize random strategy.
        
        Args:
            settings: Game configuration
        """
        super().__init__(settings)
    
    def make_guess(self, attempt: int, history: List[GuessResult]) -> Code:
        """Make a random guess.
        
        Args:
            attempt: Current attempt number (1-indexed)
            history: List of previous guesses and their feedback (ignored)
            
        Returns:
            Random valid code
        """
        from mastermind.config.constants import DEFAULT_COLORS
        
        # Get the colors to use based on num_colors setting
        colors = DEFAULT_COLORS[:self.settings.num_colors]
        
        # Generate a random code according to game settings
        return CodeGenerator.generate_random(
            self.settings.code_length,
            colors,
            self.settings.allow_duplicates
        )
    
    def reset(self) -> None:
        """Reset strategy state (no state to reset for random)."""
        pass
    
    def get_name(self) -> str:
        """Get strategy name.
        
        Returns:
            'Random' for easy identification
        """
        return "Random"
