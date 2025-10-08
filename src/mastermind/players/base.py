"""Abstract base class for Mastermind players."""

from abc import ABC, abstractmethod
from typing import List

from mastermind.game.code import Code
from mastermind.config.settings import GameSettings, GuessResult


class Player(ABC):
    """Abstract base class for all player types."""
    
    def __init__(self, name: str):
        """Initialize a player.
        
        Args:
            name: Player's name
        """
        self.name = name
    
    @abstractmethod
    def make_code(self, settings: GameSettings) -> Code:
        """Create a secret code.
        
        Args:
            settings: Game settings
            
        Returns:
            A Code object
        """
        pass
    
    @abstractmethod
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        """Make a guess.
        
        Args:
            attempt: Current attempt number
            history: List of previous guesses and feedback
            settings: Game settings
            
        Returns:
            A Code object representing the guess
        """
        pass
    
    def get_name(self) -> str:
        """Get the player's name.
        
        Returns:
            Player name
        """
        return self.name
