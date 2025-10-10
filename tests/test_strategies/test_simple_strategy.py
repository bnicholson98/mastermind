"""Tests for SimpleStrategy."""

import pytest
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code
from mastermind.game.feedback import Feedback
from mastermind.strategies.simple_strategy import SimpleStrategy


class TestSimpleStrategy:
    """Test SimpleStrategy (medium difficulty)."""
    
    def test_initialization(self):
        """Test strategy initialization."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        
        assert strategy.settings == settings
        assert strategy.get_name() == "Simple"
        assert len(strategy.possible_codes) > 0
    
    def test_generates_all_possible_codes(self):
        """Test that all codes are generated initially."""
        settings = GameSettings(code_length=2, num_colors=3, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        
        # With 2 pegs and 3 colors with duplicates: 3^2 = 9 combinations
        assert len(strategy.possible_codes) == 9
    
    def test_filters_based_on_feedback(self):
        """Test that strategy filters possibilities based on feedback."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        
        initial_count = len(strategy.possible_codes)
        
        # Make a guess and get feedback
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(1, 1), 1)
        ]
        
        guess = strategy.make_guess(2, history)
        
        # Should have filtered out some possibilities
        assert len(strategy.possible_codes) < initial_count
    
    def test_narrows_down_possibilities(self):
        """Test that strategy narrows down possibilities correctly."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        
        initial_count = len(strategy.possible_codes)
        
        # Get feedback that eliminates most codes
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(0, 0), 1),  # None of these colors are in secret
        ]
        
        guess = strategy.make_guess(2, history)
        
        # Should have significantly reduced possibilities
        assert len(strategy.possible_codes) < initial_count
        # And the guess should not contain any of the excluded colors
        assert all(peg not in ['R', 'G', 'B', 'Y'] for peg in guess.pegs)
    
    def test_reset(self):
        """Test that reset restores all possibilities."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        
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
    
    def test_handles_perfect_feedback(self):
        """Test strategy with perfect feedback."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        
        # If we get perfect feedback, should have only one possibility
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(4, 0), 1)
        ]
        
        guess = strategy.make_guess(2, history)
        
        # Should guess the same code
        assert guess.pegs == ['R', 'G', 'B', 'Y']
