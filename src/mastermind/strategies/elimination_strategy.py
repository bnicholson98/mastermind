"""Elimination strategy for Mastermind bot - Medium difficulty."""

import random
from typing import List, Set
from itertools import product

from mastermind.game.code import Code
from mastermind.game.feedback import FeedbackCalculator
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.strategies.base import Strategy


class EliminationStrategy(Strategy):
    """Elimination strategy - Medium difficulty.
    
    Maintains a set of possible codes and eliminates those that are
    inconsistent with previous feedback. Makes random guesses from
    the remaining possibilities.
    """
    
    def __init__(self):
        """Initialize the elimination strategy."""
        self.possible_codes: Set[tuple] = set()
        self.initialized = False
    
    def _initialize_possibilities(self, settings: GameSettings) -> None:
        """Initialize the set of all possible codes.
        
        Args:
            settings: Game settings
        """
        colors = [chr(ord('A') + i) for i in range(settings.num_colors)]
        
        if settings.allow_duplicates:
            # All combinations with repetition
            all_codes = product(colors, repeat=settings.code_length)
        else:
            # All permutations without repetition
            from itertools import permutations
            all_codes = permutations(colors, settings.code_length)
        
        self.possible_codes = set(all_codes)
        self.initialized = True
    
    def _is_consistent(self, code: tuple, guess: Code, feedback, settings: GameSettings) -> bool:
        """Check if a code is consistent with given guess and feedback.
        
        Args:
            code: Candidate code as tuple
            guess: The guess that was made
            feedback: The feedback received
            settings: Game settings
            
        Returns:
            True if the code could produce the same feedback for the guess
        """
        candidate = Code(list(code))
        calculated_feedback = FeedbackCalculator.calculate(candidate, guess)
        
        return (calculated_feedback.black_pegs == feedback.black_pegs and
                calculated_feedback.white_pegs == feedback.white_pegs)
    
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        """Make a guess using elimination strategy.
        
        Args:
            attempt: Current attempt number
            history: Previous guesses and feedback
            settings: Game settings
            
        Returns:
            A code from the set of remaining possibilities
        """
        # Initialize on first guess
        if not self.initialized:
            self._initialize_possibilities(settings)
        
        # Eliminate inconsistent codes based on history
        for result in history:
            self.possible_codes = {
                code for code in self.possible_codes
                if self._is_consistent(code, result.guess, result.feedback, settings)
            }
        
        # If no possibilities left (shouldn't happen), make random guess
        if not self.possible_codes:
            from mastermind.game.code import CodeGenerator
            colors = [chr(ord('A') + i) for i in range(settings.num_colors)]
            return CodeGenerator.generate_random(
                length=settings.code_length,
                colors=colors,
                allow_duplicates=settings.allow_duplicates
            )
        
        # Choose a random code from remaining possibilities
        chosen = random.choice(list(self.possible_codes))
        return Code(list(chosen))
    
    def reset(self) -> None:
        """Reset strategy state for a new game."""
        self.possible_codes = set()
        self.initialized = False
