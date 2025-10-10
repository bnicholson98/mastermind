"""Tests for BotPlayer."""

import pytest
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.code import Code
from mastermind.game.feedback import Feedback
from mastermind.players.bot import BotPlayer
from mastermind.strategies.random_strategy import RandomStrategy
from mastermind.strategies.simple_strategy import SimpleStrategy


class TestBotPlayer:
    """Test BotPlayer implementation."""
    
    def test_initialization(self):
        """Test bot player initialization."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        bot = BotPlayer("TestBot", strategy)
        
        assert bot.name == "TestBot"
        assert bot.strategy == strategy
    
    def test_get_name_includes_strategy(self):
        """Test that bot name includes strategy name."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        bot = BotPlayer("TestBot", strategy)
        
        name = bot.get_name()
        assert "TestBot" in name
        assert "Random" in name
    
    def test_make_code(self):
        """Test that bot can make a secret code."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        bot = BotPlayer("TestBot", strategy)
        
        code = bot.make_code(settings)
        
        assert len(code.pegs) == settings.code_length
        assert all(peg in 'RGBYPO' for peg in code.pegs)
    
    def test_make_guess_first_attempt(self):
        """Test bot making first guess."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = RandomStrategy(settings)
        bot = BotPlayer("TestBot", strategy)
        
        guess = bot.make_guess(1, [], settings)
        
        assert len(guess.pegs) == settings.code_length
    
    def test_make_guess_with_history(self):
        """Test bot making guess with history."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        bot = BotPlayer("TestBot", strategy)
        
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(1, 1), 1)
        ]
        
        guess = bot.make_guess(2, history, settings)
        
        assert len(guess.pegs) == settings.code_length
    
    def test_strategy_resets_on_first_attempt(self):
        """Test that strategy is reset when making first guess."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        strategy = SimpleStrategy(settings)
        bot = BotPlayer("TestBot", strategy)
        
        # Make some guesses
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(0, 0), 1)
        ]
        bot.make_guess(2, history, settings)
        
        initial_possibilities = len(strategy.possible_codes)
        
        # Start new game (attempt 1)
        bot.make_guess(1, [], settings)
        
        # Strategy should be reset (all possibilities restored)
        assert len(strategy.possible_codes) > initial_possibilities
    
    def test_different_strategies(self):
        """Test bot with different strategies."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        
        random_strategy = RandomStrategy(settings)
        simple_strategy = SimpleStrategy(settings)
        
        bot1 = BotPlayer("RandomBot", random_strategy)
        bot2 = BotPlayer("SimpleBot", simple_strategy)
        
        assert "Random" in bot1.get_name()
        assert "Simple" in bot2.get_name()
        
        guess1 = bot1.make_guess(1, [], settings)
        guess2 = bot2.make_guess(1, [], settings)
        
        # Both should make valid guesses
        assert len(guess1.pegs) == settings.code_length
        assert len(guess2.pegs) == settings.code_length
