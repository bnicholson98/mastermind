"""Human player implementation."""

from typing import List

from mastermind.players.base import Player
from mastermind.game.code import Code
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.ui.input import InputHandler
from mastermind.ui.display import Display


class HumanPlayer(Player):
    """Human player that interacts through terminal."""
    
    def __init__(self, name: str, input_handler: InputHandler = None, display: Display = None):
        """Initialize human player.
        
        Args:
            name: Player's name
            input_handler: Input handler for getting user input
            display: Display for showing information
        """
        super().__init__(name)
        self.input_handler = input_handler or InputHandler()
        self.display = display or Display()
    
    def make_code(self, settings: GameSettings) -> Code:
        """Create a secret code.
        
        Args:
            settings: Game settings
            
        Returns:
            Code created by the player
        """
        print(f"\n{self.name}, create your secret code.")
        self.display.show_colors()
        
        # Hide the screen after code is entered
        code = self.input_handler.get_code(settings)
        self.display.clear_screen()
        print(f"✅ {self.name} has created the secret code!")
        self.input_handler.press_enter_to_continue()
        
        return code
    
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        """Make a guess.
        
        Args:
            attempt: Current attempt number
            history: Previous guesses and feedback
            settings: Game settings
            
        Returns:
            Code representing the guess
        """
        print(f"\n{self.name}, attempt {attempt}/{settings.max_attempts}")
        
        # Show history if there are previous guesses
        if history:
            self.display.show_history(history)
        
        # Show available colors
        self.display.show_colors()
        
        # Get the guess
        guess = self.input_handler.get_code(settings, f"Enter your guess: ")
        
        return guess
