"""Minimax strategy for Mastermind bot - Hard difficulty."""

from typing import List, Set, Dict, Tuple
from itertools import product
from collections import Counter

from mastermind.game.code import Code
from mastermind.game.feedback import FeedbackCalculator, Feedback
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.strategies.base import Strategy


class MinimaxStrategy(Strategy):
    """Minimax strategy - Hard difficulty.
    
    Uses Knuth's minimax algorithm to minimize the worst-case number of guesses.
    For each possible guess, calculates the maximum number of possibilities that
    could remain for any feedback, then chooses the guess that minimizes this maximum.
    """
    
    def __init__(self):
        """Initialize the minimax strategy."""
        self.possible_codes: Set[tuple] = set()
        self.all_codes: List[tuple] = []
        self.initialized = False
    
    def _initialize_possibilities(self, settings: GameSettings) -> None:
        """Initialize the set of all possible codes.
        
        Args:
            settings: Game settings
        """
        colors = [chr(ord('A') + i) for i in range(settings.num_colors)]
        
        if settings.allow_duplicates:
            # All combinations with repetition
            all_codes = list(product(colors, repeat=settings.code_length))
        else:
            # All permutations without repetition
            from itertools import permutations
            all_codes = list(permutations(colors, settings.code_length))
        
        self.all_codes = all_codes
        self.possible_codes = set(all_codes)
        self.initialized = True
    
    def _get_feedback(self, secret: tuple, guess: tuple) -> Tuple[int, int]:
        """Get feedback for a guess against a secret code.
        
        Args:
            secret: Secret code as tuple
            guess: Guess code as tuple
            
        Returns:
            Tuple of (black_pegs, white_pegs)
        """
        secret_code = Code(list(secret))
        guess_code = Code(list(guess))
        feedback = FeedbackCalculator.calculate(secret_code, guess_code)
        return (feedback.black_pegs, feedback.white_pegs)
    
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
    
    def _calculate_score(self, guess: tuple, possible_codes: Set[tuple]) -> int:
        """Calculate the minimax score for a guess.
        
        The score is the size of the largest partition that would result
        from making this guess. Lower scores are better.
        
        Args:
            guess: The guess to evaluate
            possible_codes: Current set of possible codes
            
        Returns:
            The worst-case number of remaining possibilities
        """
        # Group possible codes by the feedback they would produce
        feedback_groups: Dict[Tuple[int, int], int] = Counter()
        
        for possible in possible_codes:
            feedback = self._get_feedback(possible, guess)
            feedback_groups[feedback] += 1
        
        # Return the size of the largest group (worst case)
        return max(feedback_groups.values()) if feedback_groups else 0
    
    def _find_best_guess(self, settings: GameSettings) -> tuple:
        """Find the best guess using minimax algorithm.
        
        Args:
            settings: Game settings
            
        Returns:
            The best guess as a tuple
        """
        # If only a few possibilities left, just pick one
        if len(self.possible_codes) <= 2:
            return next(iter(self.possible_codes))
        
        best_guess = None
        best_score = float('inf')
        
        # Evaluate guesses from possible codes first (prioritize)
        for guess in self.possible_codes:
            score = self._calculate_score(guess, self.possible_codes)
            
            if score < best_score:
                best_score = score
                best_guess = guess
                
            # If we found a guess that eliminates all but one, that's optimal
            if score == 1:
                break
        
        # If we have computational budget and haven't found optimal,
        # also consider guesses outside the possible set (limited search)
        if best_score > 1 and len(self.possible_codes) > 20:
            # Sample some unused codes to consider
            unused_codes = [c for c in self.all_codes if c not in self.possible_codes]
            
            # Only check a sample to keep it reasonable
            import random
            sample_size = min(50, len(unused_codes))
            sample = random.sample(unused_codes, sample_size) if len(unused_codes) > sample_size else unused_codes
            
            for guess in sample:
                score = self._calculate_score(guess, self.possible_codes)
                
                if score < best_score:
                    best_score = score
                    best_guess = guess
                    
                if score == 1:
                    break
        
        return best_guess if best_guess else next(iter(self.possible_codes))
    
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        """Make a guess using minimax strategy.
        
        Args:
            attempt: Current attempt number
            history: Previous guesses and feedback
            settings: Game settings
            
        Returns:
            The optimal guess according to minimax
        """
        # Initialize on first guess
        if not self.initialized:
            self._initialize_possibilities(settings)
            
            # First guess: use a standard good opening
            # For 4 pegs, 6 colors: "AABB" is a good start
            if settings.code_length == 4 and settings.allow_duplicates:
                return Code(['A', 'A', 'B', 'B'])
            else:
                # Otherwise, use any code from possibilities
                return Code(list(next(iter(self.possible_codes))))
        
        # Eliminate inconsistent codes based on history
        for result in history:
            self.possible_codes = {
                code for code in self.possible_codes
                if self._is_consistent(code, result.guess, result.feedback, settings)
            }
        
        # If only one possibility left, return it
        if len(self.possible_codes) == 1:
            return Code(list(next(iter(self.possible_codes))))
        
        # If no possibilities left (shouldn't happen), make random guess
        if not self.possible_codes:
            from mastermind.game.code import CodeGenerator
            colors = [chr(ord('A') + i) for i in range(settings.num_colors)]
            return CodeGenerator.generate_random(
                length=settings.code_length,
                colors=colors,
                allow_duplicates=settings.allow_duplicates
            )
        
        # Find the best guess using minimax
        best_guess = self._find_best_guess(settings)
        return Code(list(best_guess))
    
    def reset(self) -> None:
        """Reset strategy state for a new game."""
        self.possible_codes = set()
        self.all_codes = []
        self.initialized = False
