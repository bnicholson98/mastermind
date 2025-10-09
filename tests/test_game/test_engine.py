"""Unit tests for GameEngine class."""

from typing import List

from mastermind.game.engine import GameEngine
from mastermind.game.code import Code, CodeGenerator
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.players.base import Player


class SimpleMockPlayer(Player):
    """Simple mock player for unit testing."""
    
    def __init__(self, name: str, code: Code = None, guesses: List[Code] = None):
        """Initialize with a single code and guess sequence."""
        super().__init__(name)
        self.code = code or Code(['R', 'G', 'B', 'Y'])
        self.guesses = guesses or [Code(['R', 'G', 'B', 'Y'])]
        self.guess_index = 0
    
    def make_code(self, settings: GameSettings) -> Code:
        return self.code
    
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        guess = self.guesses[self.guess_index % len(self.guesses)]
        self.guess_index += 1
        return guess


class TestGameEngine:
    """Unit tests for GameEngine."""
    
    def test_engine_initialization(self):
        """Test engine initializes correctly."""
        settings = GameSettings()
        p1 = SimpleMockPlayer("P1")
        p2 = SimpleMockPlayer("P2")
        
        engine = GameEngine(settings, p1, p2)
        
        assert engine.settings == settings
        assert engine.player1 == p1
        assert engine.player2 == p2
        assert engine.code_maker == p1
        assert engine.code_breaker == p2
    
    def test_switch_players(self):
        """Test role switching."""
        settings = GameSettings()
        p1 = SimpleMockPlayer("P1")
        p2 = SimpleMockPlayer("P2")
        
        engine = GameEngine(settings, p1, p2)
        assert engine.code_maker == p1
        
        engine.switch_players()
        assert engine.code_maker == p2
        assert engine.code_breaker == p1
        
        engine.switch_players()
        assert engine.code_maker == p1
    
    def test_single_round_perfect_guess(self):
        """Test a round where breaker guesses correctly on first try."""
        settings = GameSettings(num_rounds=1, code_length=4, max_attempts=10)
        
        secret = Code(['R', 'G', 'B', 'Y'])
        p1 = SimpleMockPlayer("Maker", code=secret)
        p2 = SimpleMockPlayer("Breaker", guesses=[secret])
        
        engine = GameEngine(settings, p1, p2)
        result = engine.run()
        
        # Now 1 round = 2 games (each player as maker once)
        assert len(result.rounds) == 2
        round_result = result.rounds[0]  # Check first game
        
        assert round_result.code_broken
        assert round_result.attempts_used == 1
        assert round_result.points_awarded == 1  # 1 point for 1 attempt
    
    def test_single_round_max_attempts(self):
        """Test when breaker uses all attempts."""
        settings = GameSettings(num_rounds=1, code_length=4, max_attempts=3)
        
        secret = Code(['R', 'G', 'B', 'Y'])
        wrong = Code(['P', 'O', 'P', 'O'])
        
        p1 = SimpleMockPlayer("Maker", code=secret)
        p2 = SimpleMockPlayer("Breaker", guesses=[wrong])
        
        engine = GameEngine(settings, p1, p2)
        result = engine.run()
        
        round_result = result.rounds[0]
        assert not round_result.code_broken
        assert round_result.attempts_used == 3
        assert round_result.points_awarded == 4  # 3 + 1 for not broken
    
    def test_guess_history_recorded(self):
        """Test that guess history is properly recorded."""
        settings = GameSettings(num_rounds=1, max_attempts=10)
        
        secret = Code(['R', 'G', 'B', 'Y'])
        guesses = [
            Code(['P', 'O', 'P', 'O']),
            Code(['R', 'O', 'P', 'O']),
            Code(['R', 'G', 'B', 'Y']),
        ]
        
        p1 = SimpleMockPlayer("Maker", code=secret)
        p2 = SimpleMockPlayer("Breaker", guesses=guesses)
        
        engine = GameEngine(settings, p1, p2)
        result = engine.run()
        
        history = result.rounds[0].guess_history
        assert len(history) == 3
        assert history[0].attempt_number == 1
        assert history[1].attempt_number == 2
        assert history[2].attempt_number == 3
        assert history[2].feedback.black_pegs == 4
