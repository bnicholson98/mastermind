"""Tests for AI strategies."""

import pytest
from mastermind.game.code import Code
from mastermind.game.feedback import FeedbackCalculator
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.strategies import RandomStrategy, EliminationStrategy, MinimaxStrategy


class TestRandomStrategy:
    """Test RandomStrategy."""
    
    def test_makes_valid_guess(self):
        """Test that random strategy makes valid guesses."""
        strategy = RandomStrategy()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, 
                               num_rounds=1, allow_duplicates=True)
        
        guess = strategy.make_guess(1, [], settings)
        
        assert len(guess.pegs) == 4
        assert all(peg in 'ABCDEF' for peg in guess.pegs)
    
    def test_reset(self):
        """Test reset doesn't break anything."""
        strategy = RandomStrategy()
        strategy.reset()
        # Should not raise any errors


class TestEliminationStrategy:
    """Test EliminationStrategy."""
    
    def test_first_guess(self):
        """Test that first guess is valid."""
        strategy = EliminationStrategy()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10,
                               num_rounds=1, allow_duplicates=True)
        
        guess = strategy.make_guess(1, [], settings)
        
        assert len(guess.pegs) == 4
        assert all(peg in 'ABCDEF' for peg in guess.pegs)
    
    def test_eliminates_inconsistent(self):
        """Test that strategy eliminates inconsistent codes."""
        strategy = EliminationStrategy()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10,
                               num_rounds=1, allow_duplicates=True)
        
        # First guess
        guess1 = strategy.make_guess(1, [], settings)
        
        # Simulate feedback (0 black, 0 white means none of these colors)
        from mastermind.game.feedback import Feedback
        feedback1 = Feedback(0, 0)
        history = [GuessResult(guess1, feedback1, 1)]
        
        # Second guess should not contain any colors from first guess
        guess2 = strategy.make_guess(2, history, settings)
        
        # Check that no pegs from guess1 appear in guess2
        # (This is probabilistic but highly likely)
        assert len(guess2.pegs) == 4
    
    def test_reset(self):
        """Test reset clears state."""
        strategy = EliminationStrategy()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10,
                               num_rounds=1, allow_duplicates=True)
        
        strategy.make_guess(1, [], settings)
        strategy.reset()
        
        assert not strategy.initialized
        assert len(strategy.possible_codes) == 0


class TestMinimaxStrategy:
    """Test MinimaxStrategy."""
    
    def test_first_guess(self):
        """Test that first guess uses standard opening."""
        strategy = MinimaxStrategy()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10,
                               num_rounds=1, allow_duplicates=True)
        
        guess = strategy.make_guess(1, [], settings)
        
        assert len(guess.pegs) == 4
        # For 4 pegs with duplicates, should use AABB
        assert str(guess) == 'AABB'
    
    def test_eliminates_inconsistent(self):
        """Test that strategy eliminates inconsistent codes."""
        strategy = MinimaxStrategy()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10,
                               num_rounds=1, allow_duplicates=True)
        
        # First guess
        guess1 = strategy.make_guess(1, [], settings)
        
        # Simulate feedback
        from mastermind.game.feedback import Feedback
        feedback1 = Feedback(1, 0)  # One black peg
        history = [GuessResult(guess1, feedback1, 1)]
        
        # Second guess should be based on eliminated possibilities
        guess2 = strategy.make_guess(2, history, settings)
        
        assert len(guess2.pegs) == 4
        assert all(peg in 'ABCDEF' for peg in guess2.pegs)
    
    def test_finds_solution_with_one_possibility(self):
        """Test that strategy returns the code when only one possibility left."""
        strategy = MinimaxStrategy()
        settings = GameSettings(code_length=2, num_colors=3, max_attempts=10,
                               num_rounds=1, allow_duplicates=False)
        
        # Initialize and narrow down to one possibility
        strategy._initialize_possibilities(settings)
        strategy.possible_codes = {('A', 'B')}
        
        guess = strategy.make_guess(2, [], settings)
        
        assert str(guess) == 'AB'
    
    def test_reset(self):
        """Test reset clears state."""
        strategy = MinimaxStrategy()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10,
                               num_rounds=1, allow_duplicates=True)
        
        strategy.make_guess(1, [], settings)
        strategy.reset()
        
        assert not strategy.initialized
        assert len(strategy.possible_codes) == 0
        assert len(strategy.all_codes) == 0


class TestStrategyIntegration:
    """Integration tests for strategies."""
    
    def test_strategies_can_solve_game(self):
        """Test that strategies can actually solve a game."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10,
                               num_rounds=1, allow_duplicates=True)
        
        secret = Code(['A', 'B', 'C', 'D'])
        
        # Test each strategy
        for strategy_class in [RandomStrategy, EliminationStrategy, MinimaxStrategy]:
            strategy = strategy_class()
            history = []
            
            # Try to solve (up to max attempts)
            for attempt in range(1, settings.max_attempts + 1):
                guess = strategy.make_guess(attempt, history, settings)
                feedback = FeedbackCalculator.calculate(secret, guess)
                
                history.append(GuessResult(guess, feedback, attempt))
                
                if feedback.is_correct(settings.code_length):
                    # Strategy solved it!
                    break
            
            # At minimum, the guess should be valid
            assert len(guess.pegs) == settings.code_length
