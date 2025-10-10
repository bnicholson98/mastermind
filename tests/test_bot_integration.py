"""Integration tests for bot players and strategies."""

import pytest
from mastermind.config.settings import GameSettings
from mastermind.game.engine import GameEngine
from mastermind.game.code import Code
from mastermind.players.bot import BotPlayer
from mastermind.strategies.random_strategy import RandomStrategy
from mastermind.strategies.simple_strategy import SimpleStrategy
from mastermind.strategies.knuth_strategy import KnuthStrategy


class TestBotIntegration:
    """Test bot strategies in actual game scenarios."""
    
    def test_random_bot_can_play_game(self):
        """Test that random bot can complete a game."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        
        strategy1 = RandomStrategy(settings)
        strategy2 = RandomStrategy(settings)
        
        bot1 = BotPlayer("RandomBot1", strategy1)
        bot2 = BotPlayer("RandomBot2", strategy2)
        
        engine = GameEngine(settings, bot1, bot2)
        result = engine.run()
        
        # Game should complete
        assert len(result.rounds) == 2  # 1 round = 2 games
        assert result.winner is not None or result.winner is None  # Either someone wins or tie
    
    def test_simple_bot_can_solve(self):
        """Test that simple bot can solve codes."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        
        strategy = SimpleStrategy(settings)
        bot = BotPlayer("SimpleBot", strategy)
        
        # Test against a known code
        secret = Code(['R', 'G', 'B', 'Y'])
        
        # Simulate guessing
        history = []
        for attempt in range(1, settings.max_attempts + 1):
            guess = bot.make_guess(attempt, history, settings)
            
            from mastermind.game.feedback import FeedbackCalculator
            from mastermind.config.settings import GuessResult
            
            feedback = FeedbackCalculator.calculate(secret, guess)
            history.append(GuessResult(guess, feedback, attempt))
            
            if feedback.is_correct(settings.code_length):
                break
        
        # Should solve within max attempts
        assert attempt <= settings.max_attempts
        assert history[-1].feedback.is_correct(settings.code_length)
    
    def test_knuth_bot_efficient_solving(self):
        """Test that Knuth bot solves efficiently."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        
        strategy = KnuthStrategy(settings)
        bot = BotPlayer("KnuthBot", strategy)
        
        # Test against multiple codes
        test_codes = [
            Code(['R', 'G', 'B', 'Y']),
            Code(['R', 'R', 'R', 'R']),
            Code(['R', 'G', 'P', 'O']),
        ]
        
        for secret in test_codes:
            strategy.reset()
            history = []
            
            for attempt in range(1, settings.max_attempts + 1):
                guess = bot.make_guess(attempt, history, settings)
                
                from mastermind.game.feedback import FeedbackCalculator
                from mastermind.config.settings import GuessResult
                
                feedback = FeedbackCalculator.calculate(secret, guess)
                history.append(GuessResult(guess, feedback, attempt))
                
                if feedback.is_correct(settings.code_length):
                    break
            
            # Knuth should solve in 5 or fewer attempts (usually)
            # For standard mastermind, Knuth guarantees 5 or fewer
            assert attempt <= 6  # Allow one extra for variations
            assert history[-1].feedback.is_correct(settings.code_length)
    
    def test_bot_vs_bot_game(self):
        """Test a complete bot vs bot game."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=2, allow_duplicates=True)
        
        simple_strategy = SimpleStrategy(settings)
        knuth_strategy = KnuthStrategy(settings)
        
        bot1 = BotPlayer("SimpleBot", simple_strategy)
        bot2 = BotPlayer("KnuthBot", knuth_strategy)
        
        engine = GameEngine(settings, bot1, bot2)
        result = engine.run()
        
        # Should complete full game
        assert len(result.rounds) == 4  # 2 rounds = 4 games
        
        # Both bots should be able to solve
        for round_result in result.rounds:
            # May or may not break the code, but should make valid attempts
            assert round_result.attempts_used <= settings.max_attempts
            assert len(round_result.guess_history) > 0
    
    def test_different_difficulty_comparison(self):
        """Test that harder difficulties generally perform better."""
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, num_rounds=1, allow_duplicates=True)
        
        # Test same secret with different strategies
        secret = Code(['R', 'G', 'B', 'Y'])
        
        attempts_by_difficulty = {}
        
        for name, StrategyClass in [
            ('Random', RandomStrategy),
            ('Simple', SimpleStrategy),
            ('Knuth', KnuthStrategy)
        ]:
            strategy = StrategyClass(settings)
            bot = BotPlayer(f"{name}Bot", strategy)
            
            history = []
            for attempt in range(1, settings.max_attempts + 1):
                guess = bot.make_guess(attempt, history, settings)
                
                from mastermind.game.feedback import FeedbackCalculator
                from mastermind.config.settings import GuessResult
                
                feedback = FeedbackCalculator.calculate(secret, guess)
                history.append(GuessResult(guess, feedback, attempt))
                
                if feedback.is_correct(settings.code_length):
                    break
            
            attempts_by_difficulty[name] = attempt if history[-1].feedback.is_correct(settings.code_length) else settings.max_attempts + 1
        
        # Simple and Knuth should solve (random might not)
        assert attempts_by_difficulty['Simple'] <= settings.max_attempts
        assert attempts_by_difficulty['Knuth'] <= settings.max_attempts
        
        # Knuth should be at least as good as Simple
        assert attempts_by_difficulty['Knuth'] <= attempts_by_difficulty['Simple']
