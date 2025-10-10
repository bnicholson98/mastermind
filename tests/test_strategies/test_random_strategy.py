"""Tests for RandomStrategy."""

import pytest
from mastermind.config.settings import GameSettings
from mastermind.strategies.random_strategy import RandomStrategy


class TestRandomStrategy:
    """Test RandomStrategy (easy difficulty)."""
    
    def test_initialization(self):
        """Test strategy initialization."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        
        assert strategy.settings == settings
        assert strategy.get_name() == "Random"
    
    def test_make_guess_returns_valid_code(self):
        """Test that guesses are valid codes."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        
        guess = strategy.make_guess(1, [])
        
        assert len(guess.pegs) == settings.code_length
        assert all(peg in 'RGBYPO' for peg in guess.pegs)
    
    def test_make_guess_without_duplicates(self):
        """Test that guesses respect no-duplicates setting."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=False)
        strategy = RandomStrategy(settings)
        
        guess = strategy.make_guess(1, [])
        
        # Check no duplicates
        assert len(set(guess.pegs)) == len(guess.pegs)
    
    def test_reset_does_not_crash(self):
        """Test that reset can be called."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        
        strategy.reset()  # Should not crash
    
    def test_ignores_history(self):
        """Test that random strategy ignores history."""
        from mastermind.config.settings import GuessResult
        from mastermind.game.code import Code
        from mastermind.game.feedback import Feedback
        
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(0, 0), 1)
        ]
        
        # Should still return a valid guess (won't use history to improve)
        guess = strategy.make_guess(2, history)
        assert len(guess.pegs) == settings.code_length
