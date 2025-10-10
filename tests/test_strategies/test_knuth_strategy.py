"""Tests for KnuthStrategy."""

import pytest
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code
from mastermind.game.feedback import Feedback
from mastermind.strategies.knuth_strategy import KnuthStrategy


class TestKnuthStrategy:
    """Test KnuthStrategy (hard difficulty)."""
    
    def test_initialization(self):
        """Test strategy initialization."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = KnuthStrategy(settings)
        
        assert strategy.settings == settings
        assert strategy.get_name() == "Knuth"
        assert len(strategy.possible_codes) > 0
        assert len(strategy.all_codes) > 0
    
    def test_first_guess_is_deterministic(self):
        """Test that first guess is consistent."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = KnuthStrategy(settings)
        
        guess1 = strategy.make_guess(1, [])
        
        strategy.reset()
        guess2 = strategy.make_guess(1, [])
        
        # First guess should be the same
        assert guess1.pegs == guess2.pegs
    
    def test_filters_based_on_feedback(self):
        """Test that strategy filters possibilities based on feedback."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = KnuthStrategy(settings)
        
        initial_count = len(strategy.possible_codes)
        
        # Make a guess and get feedback
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(1, 1), 1)
        ]
        
        guess = strategy.make_guess(2, history)
        
        # Should have filtered out some possibilities
        assert len(strategy.possible_codes) < initial_count
    
    def test_solves_when_one_possibility_remains(self):
        """Test that strategy guesses immediately when only one option left."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = KnuthStrategy(settings)
        
        # Manually set to one possibility
        strategy.possible_codes = {('R', 'G', 'B', 'Y')}
        
        guess = strategy.make_guess(2, [])
        
        assert guess.pegs == ['R', 'G', 'B', 'Y']
    
    def test_reset(self):
        """Test that reset restores all possibilities."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = KnuthStrategy(settings)
        
        initial_count = len(strategy.possible_codes)
        
        # Filter some out
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(0, 0), 1)
        ]
        strategy.make_guess(2, history)
        
        # Reset
        strategy.reset()
        
        # Should restore all codes
        assert len(strategy.possible_codes) == initial_count
    
    def test_minimax_reduces_possibilities(self):
        """Test that minimax strategy is smarter than random."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = KnuthStrategy(settings)
        
        # After a few guesses, should have narrowed down significantly
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(2, 0), 1),
            GuessResult(Code(['R', 'G', 'P', 'O']), Feedback(2, 0), 2),
        ]
        
        for result in history:
            strategy.make_guess(result.attempt_number + 1, history[:result.attempt_number])
        
        # Should have significantly reduced possibilities
        assert len(strategy.possible_codes) < 100
    
    def test_handles_small_search_space(self):
        """Test strategy works with small number of colors."""
        settings = GameSettings(code_length=2, num_colors=3, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = KnuthStrategy(settings)
        
        guess = strategy.make_guess(1, [])
        
        assert len(guess.pegs) == 2
        assert all(peg in 'RGB' for peg in guess.pegs)
