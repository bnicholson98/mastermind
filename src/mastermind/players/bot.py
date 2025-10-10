"""Bot (AI) player implementation."""

from typing import List

from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code, CodeGenerator
from mastermind.players.base import Player
from mastermind.strategies.base import GuessingStrategy


class BotPlayer(Player):
    """AI player that uses a guessing strategy."""
    
    def __init__(self, name: str, strategy: GuessingStrategy):
        """Initialize bot player.
        
        Args:
            name: Name for the bot
            strategy: Guessing strategy to use
        """
        self.name = name
        self.strategy = strategy
    
    def get_name(self) -> str:
        """Get player name.
        
        Returns:
            Bot's name with strategy in parentheses
        """
        return f"{self.name} ({self.strategy.get_name()})"
    
    def make_code(self, settings: GameSettings) -> Code:
        """Generate a secret code.
        
        Args:
            settings: Game settings
            
        Returns:
            Random secret code
        """
        from mastermind.config.constants import DEFAULT_COLORS
        
        colors = DEFAULT_COLORS[:settings.num_colors]
        return CodeGenerator.generate_random(
            settings.code_length,
            colors,
            settings.allow_duplicates
        )
    
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        """Make a guess using the bot's strategy.
        
        Args:
            attempt: Current attempt number
            history: Previous guesses and feedback
            settings: Game settings
            
        Returns:
            Next guess based on strategy
        """
        # Reset strategy if this is the first attempt
        if attempt == 1:
            self.strategy.reset()
        
        return self.strategy.make_guess(attempt, history)
