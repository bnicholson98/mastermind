"""Simple constraint satisfaction strategy (Medium difficulty)."""

from typing import List, Set

from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code
from mastermind.game.feedback import FeedbackCalculator
from mastermind.strategies.base import GuessingStrategy


class SimpleStrategy(GuessingStrategy):
    """Simple constraint satisfaction strategy.
    
    This is a medium difficulty level that:
    1. Generates all possible codes
    2. Filters based on feedback from previous guesses
    3. Picks the first remaining possibility
    
    More intelligent than random but not optimal like Knuth's algorithm.
    """
    
    def __init__(self, settings: GameSettings):
        """Initialize simple strategy.
        
        Args:
            settings: Game configuration
        """
        super().__init__(settings)
        self.possible_codes: Set[tuple] = set()
        self.reset()
    
    def reset(self) -> None:
        """Reset strategy state for a new game."""
        self.possible_codes = self._generate_all_codes()
    
    def _generate_all_codes(self) -> Set[tuple]:
        """Generate all possible codes as tuples.
        
        Returns:
            Set of all possible code combinations
        """
        from mastermind.config.constants import DEFAULT_COLORS
        
        colors = DEFAULT_COLORS[:self.settings.num_colors]
        codes = set()
        
        def generate(current, remaining):
            if remaining == 0:
                codes.add(tuple(current))
                return
            
            for color in colors:
                if self.settings.allow_duplicates or color not in current:
                    generate(current + [color], remaining - 1)
        
        generate([], self.settings.code_length)
        return codes
    
    def make_guess(self, attempt: int, history: List[GuessResult]) -> Code:
        """Make a guess based on constraint satisfaction.
        
        Uses a simpler strategy than Knuth - no minimax optimization.
        Just filters possibilities and picks randomly, which is less
        efficient but still better than purely random guessing.
        
        Args:
            attempt: Current attempt number (1-indexed)
            history: List of previous guesses and their feedback
            
        Returns:
            Next guess that satisfies all constraints
        """
        import random
        from mastermind.config.constants import DEFAULT_COLORS
        
        # First guess: use a different strategy than Knuth (less optimal)
        # Pick a random valid code instead of the optimal starting guess
        if attempt == 1:
            colors = DEFAULT_COLORS[:self.settings.num_colors]
            # Make a random first guess (not optimal like Knuth)
            first_guess = []
            available = list(colors) if self.settings.allow_duplicates else list(colors)
            for _ in range(self.settings.code_length):
                if not self.settings.allow_duplicates and not available:
                    break
                color = random.choice(available)
                first_guess.append(color)
                if not self.settings.allow_duplicates:
                    available.remove(color)
            return Code(first_guess)
        
        # Filter possible codes based on all previous feedback
        if history:
            self._filter_possibilities(history[-1])
        
        # If no possibilities remain (shouldn't happen), generate random
        if not self.possible_codes:
            from mastermind.game.code import CodeGenerator
            colors = DEFAULT_COLORS[:self.settings.num_colors]
            return CodeGenerator.generate_random(
                self.settings.code_length,
                colors,
                self.settings.allow_duplicates
            )
        
        # Simple strategy: Just pick randomly from remaining possibilities
        # No minimax optimization like Knuth uses
        possible_list = list(self.possible_codes)
        next_guess = random.choice(possible_list)
        
        return Code(list(next_guess))
    
    def _filter_possibilities(self, last_result: GuessResult) -> None:
        """Filter possible codes based on last guess feedback.
        
        Args:
            last_result: Most recent guess and its feedback
        """
        last_guess = last_result.guess
        last_feedback = last_result.feedback
        
        # Remove codes that wouldn't produce the same feedback
        self.possible_codes = {
            code_tuple for code_tuple in self.possible_codes
            if self._would_give_same_feedback(
                Code(list(code_tuple)),
                last_guess,
                last_feedback
            )
        }
    
    def _would_give_same_feedback(self, possible_secret, guess, expected_feedback):
        """Check if a code would give the same feedback as we received.
        
        Args:
            possible_secret: A possible secret code to test
            guess: The guess that was made
            expected_feedback: The feedback that was received
            
        Returns:
            True if this secret would give the same feedback
        """
        actual_feedback = FeedbackCalculator.calculate(possible_secret, guess)
        return actual_feedback == expected_feedback
    
    def get_name(self) -> str:
        """Get strategy name.
        
        Returns:
            'Simple' for easy identification
        """
        return "Simple"
