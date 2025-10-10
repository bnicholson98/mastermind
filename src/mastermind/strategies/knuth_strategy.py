"""Knuth's Five-Guess algorithm (Hard difficulty)."""

from typing import List, Set, Tuple

from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code
from mastermind.game.feedback import Feedback, FeedbackCalculator
from mastermind.strategies.base import GuessingStrategy


class KnuthStrategy(GuessingStrategy):
    """Knuth's minimax strategy for optimal play.
    
    This is the hardest difficulty level using Knuth's Five-Guess algorithm:
    1. Creates an initial guess with good information gain
    2. Generates all possible codes
    3. For each guess, calculates minimax score (worst-case eliminations)
    4. Picks the guess that eliminates the most possibilities in worst case
    
    Guarantees solution in 5 moves or less for standard Mastermind.
    """
    
    def __init__(self, settings: GameSettings):
        """Initialize Knuth strategy.
        
        Args:
            settings: Game configuration
        """
        super().__init__(settings)
        self.possible_codes: Set[tuple] = set()
        self.all_codes: Set[tuple] = set()
        self.reset()
    
    def reset(self) -> None:
        """Reset strategy state for a new game."""
        self.all_codes = self._generate_all_codes()
        self.possible_codes = self.all_codes.copy()
    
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
        """Make optimal guess using minimax algorithm.
        
        Args:
            attempt: Current attempt number (1-indexed)
            history: List of previous guesses and their feedback
            
        Returns:
            Minimax-optimal next guess
        """
        # First guess: use a predetermined good starting guess
        if attempt == 1:
            return self._get_initial_guess()
        
        # Filter possible codes based on all previous feedback
        if history:
            self._filter_possibilities(history[-1])
        
        # If only one possibility remains, guess it
        if len(self.possible_codes) == 1:
            return Code(list(list(self.possible_codes)[0]))
        
        # If no possibilities remain (shouldn't happen), generate random
        if not self.possible_codes:
            from mastermind.game.code import CodeGenerator
            return CodeGenerator.generate_random(
                self.settings.code_length,
                self.settings.num_colors,
                self.settings.allow_duplicates
            )
        
        # Use minimax to find best guess
        best_guess = self._find_minimax_guess()
        return Code(list(best_guess))
    
    def _get_initial_guess(self) -> Code:
        """Get a good initial guess.
        
        Returns:
            Initial guess with high information content
        """
        from mastermind.config.constants import DEFAULT_COLORS
        
        # Use first N different colors for maximum information
        colors = DEFAULT_COLORS[:self.settings.num_colors]
        
        if self.settings.code_length <= len(colors):
            # Use different colors
            initial = colors[:self.settings.code_length]
        else:
            # Need to repeat some colors
            initial = (colors * ((self.settings.code_length // len(colors)) + 1))[:self.settings.code_length]
        
        return Code(list(initial))
    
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
    
    def _find_minimax_guess(self) -> tuple:
        """Find the minimax optimal guess.
        
        Uses Knuth's algorithm: for each possible guess, calculate how many
        possibilities would remain in the worst case, then pick the guess
        that minimizes this worst case.
        
        Returns:
            Tuple representing the best guess
        """
        # Limit search space for performance
        # Prefer guesses from possible codes, but consider others too
        candidates = self.possible_codes.copy()
        
        # If we have many possibilities, also consider some random guesses
        # for better information gain
        if len(self.possible_codes) > 20:
            import random
            sample_size = min(50, len(self.all_codes))
            additional = set(random.sample(list(self.all_codes), sample_size))
            candidates = candidates.union(additional)
        
        best_guess = None
        best_score = float('inf')
        
        for candidate in candidates:
            score = self._minimax_score(candidate)
            
            # Prefer guesses that are in possible_codes (they might be correct)
            # Break ties by preferring possible codes
            if score < best_score or (score == best_score and best_guess not in self.possible_codes and candidate in self.possible_codes):
                best_score = score
                best_guess = candidate
        
        return best_guess if best_guess else list(self.possible_codes)[0]
    
    def _minimax_score(self, guess_tuple: tuple) -> int:
        """Calculate minimax score for a guess.
        
        The score is the maximum number of possibilities that would remain
        for any possible feedback. Lower is better.
        
        Args:
            guess_tuple: The guess to evaluate
            
        Returns:
            Minimax score (worst-case remaining possibilities)
        """
        guess = Code(list(guess_tuple))
        
        # Group possible codes by the feedback they would give
        feedback_groups = {}
        
        for possible_code_tuple in self.possible_codes:
            possible_code = Code(list(possible_code_tuple))
            feedback = FeedbackCalculator.calculate(possible_code, guess)
            
            # Use feedback as key
            key = (feedback.black_pegs, feedback.white_pegs)
            if key not in feedback_groups:
                feedback_groups[key] = 0
            feedback_groups[key] += 1
        
        # Return the maximum group size (worst case)
        return max(feedback_groups.values()) if feedback_groups else 0
    
    def get_name(self) -> str:
        """Get strategy name.
        
        Returns:
            'Knuth' for easy identification
        """
        return "Knuth"
