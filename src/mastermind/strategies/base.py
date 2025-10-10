"""Base strategy interface for AI guessing algorithms."""

from abc import ABC, abstractmethod
from typing import List

from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code


class GuessingStrategy(ABC):
    """Abstract base class for guessing strategies."""
    
    def __init__(self, settings: GameSettings):
        """Initialize strategy with game settings.
        
        Args:
            settings: Game configuration
        """
        self.settings = settings
    
    @abstractmethod
    def make_guess(self, attempt: int, history: List[GuessResult]) -> Code:
        """Make a guess based on previous attempts.
        
        Args:
            attempt: Current attempt number (1-indexed)
            history: List of previous guesses and their feedback
            
        Returns:
            Code representing the next guess
        """
        pass
    
    @abstractmethod
    def reset(self) -> None:
        """Reset strategy state for a new game."""
        pass
    
    def get_name(self) -> str:
        """Get the name of this strategy.
        
        Returns:
            Strategy name
        """
        return self.__class__.__name__
