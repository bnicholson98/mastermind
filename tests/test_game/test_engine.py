"""Tests for GameEngine - includes integration tests."""

import pytest
from typing import List

from mastermind.game.engine import GameEngine
from mastermind.game.code import Code, CodeGenerator
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.players.base import Player


class MockPlayer(Player):
    """Mock player for testing."""
    
    def __init__(self, name: str, codes_to_make: List[Code] = None, guesses: List[List[Code]] = None):
        """Initialize mock player with predefined behaviors.
        
        Args:
            name: Player name
            codes_to_make: List of codes to create (one per round as maker)
            guesses: List of guess sequences (one list per round as breaker)
        """
        super().__init__(name)
        self.codes_to_make = codes_to_make or []
        self.guesses = guesses or []  # List of lists
        self.code_index = 0
        self.guess_round = 0
        self.guess_attempt = 0
    
    def make_code(self, settings: GameSettings) -> Code:
        """Return predefined code."""
        if self.code_index < len(self.codes_to_make):
            code = self.codes_to_make[self.code_index]
            self.code_index += 1
            return code
        # Fallback to random
        return CodeGenerator.generate_random(
            settings.code_length,
            ['R', 'G', 'B', 'Y', 'P', 'O'][:settings.num_colors],
            settings.allow_duplicates
        )
    
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        """Return predefined guess."""
        # Start new round if attempt is 1
        if attempt == 1:
            self.guess_attempt = 0
        
        if self.guess_round < len(self.guesses) and self.guess_attempt < len(self.guesses[self.guess_round]):
            guess = self.guesses[self.guess_round][self.guess_attempt]
            self.guess_attempt += 1
            # If we just used the last guess in this round's sequence, move to next round
            if self.guess_attempt >= len(self.guesses[self.guess_round]):
                self.guess_round += 1
            return guess
        
        # Fallback to random
        return CodeGenerator.generate_random(
            settings.code_length,
            ['R', 'G', 'B', 'Y', 'P', 'O'][:settings.num_colors],
            settings.allow_duplicates
        )


class TestGameEngine:
    """Test GameEngine class - integration tests."""
    
    def test_single_round_perfect_guess(self):
        """Test a game where breaker guesses correctly on first try."""
        settings = GameSettings(num_rounds=1, code_length=4, max_attempts=10)
        
        secret = Code(['R', 'G', 'B', 'Y'])
        player1 = MockPlayer("Maker", codes_to_make=[secret])
        player2 = MockPlayer("Breaker", guesses=[[secret]])  # Correct guess on first try
        
        engine = GameEngine(settings, player1, player2)
        result = engine.run()
        
        assert len(result.rounds) == 1
        round_result = result.rounds[0]
        
        assert round_result.code_broken
        assert round_result.attempts_used == 1
        assert round_result.points_awarded == 9  # 10 - 1 = 9
        assert round_result.code_maker == "Maker"
        assert round_result.code_breaker == "Breaker"
    
    def test_single_round_never_guessed(self):
        """Test when breaker never guesses correctly."""
        settings = GameSettings(num_rounds=1, code_length=4, max_attempts=3)
        
        secret = Code(['R', 'G', 'B', 'Y'])
        wrong_guess = Code(['P', 'O', 'P', 'O'])
        
        player1 = MockPlayer("Maker", codes_to_make=[secret])
        player2 = MockPlayer("Breaker", guesses=[[wrong_guess, wrong_guess, wrong_guess]])
        
        engine = GameEngine(settings, player1, player2)
        result = engine.run()
        
        round_result = result.rounds[0]
        assert not round_result.code_broken
        assert round_result.attempts_used == 3
        assert round_result.points_awarded == 10  # Max points for unbroken code
    
    def test_single_round_multiple_attempts(self):
        """Test when breaker needs multiple attempts."""
        settings = GameSettings(num_rounds=1, code_length=4, max_attempts=10)
        
        secret = Code(['R', 'G', 'B', 'Y'])
        guesses = [[
            Code(['P', 'O', 'P', 'O']),  # Wrong
            Code(['R', 'O', 'P', 'O']),  # Partial
            Code(['R', 'G', 'B', 'Y']),  # Correct!
        ]]
        
        player1 = MockPlayer("Maker", codes_to_make=[secret])
        player2 = MockPlayer("Breaker", guesses=guesses)
        
        engine = GameEngine(settings, player1, player2)
        result = engine.run()
        
        round_result = result.rounds[0]
        assert round_result.code_broken
        assert round_result.attempts_used == 3
        assert round_result.points_awarded == 7  # 10 - 3 = 7
        assert len(round_result.guess_history) == 3
    
    def test_multiple_rounds_with_role_switching(self):
        """Test complete game with role switching between rounds."""
        settings = GameSettings(num_rounds=4, code_length=4, max_attempts=10)
        
        # Player 1 will make these codes, player 2 will make these codes
        codes_p1 = [Code(['R', 'G', 'B', 'Y']), Code(['R', 'R', 'G', 'G'])]
        codes_p2 = [Code(['P', 'O', 'P', 'O']), Code(['Y', 'Y', 'B', 'B'])]
        
        # Guesses that work for the codes (one sequence per round as breaker)
        # Round 1: Player2 breaks Player1's code
        # Round 2: Player1 breaks Player2's code
        # Round 3: Player2 breaks Player1's code
        # Round 4: Player1 breaks Player2's code
        guesses_p1 = [[Code(['P', 'O', 'P', 'O'])], [Code(['Y', 'Y', 'B', 'B'])]]  # Correct on first try for rounds 2 and 4
        guesses_p2 = [[Code(['R', 'G', 'B', 'Y'])], [Code(['R', 'R', 'G', 'G'])]]  # Correct on first try for rounds 1 and 3
        
        player1 = MockPlayer("Player1", codes_to_make=codes_p1, guesses=guesses_p1)
        player2 = MockPlayer("Player2", codes_to_make=codes_p2, guesses=guesses_p2)
        
        engine = GameEngine(settings, player1, player2)
        result = engine.run()
        
        # Check we have 4 rounds
        assert len(result.rounds) == 4
        
        # Check role switching
        assert result.rounds[0].code_maker == "Player1"
        assert result.rounds[0].code_breaker == "Player2"
        assert result.rounds[1].code_maker == "Player2"
        assert result.rounds[1].code_breaker == "Player1"
        assert result.rounds[2].code_maker == "Player1"
        assert result.rounds[2].code_breaker == "Player2"
        
        # All codes should be broken on first attempt (9 points each)
        for round_result in result.rounds:
            assert round_result.code_broken
            assert round_result.attempts_used == 1
            assert round_result.points_awarded == 9
    
    def test_scoreboard_integration(self):
        """Test that scoreboard correctly accumulates across rounds."""
        settings = GameSettings(num_rounds=3, code_length=4, max_attempts=10)
        
        secret1 = Code(['R', 'G', 'B', 'Y'])
        secret2 = Code(['P', 'O', 'P', 'O'])
        
        # Player1 makes codes in rounds 1 and 3
        # Player2 makes code in round 2
        codes_p1 = [secret1, secret2]
        codes_p2 = [secret2]  # Player2 makes POPO
        
        # Round 1: Player2 breaks Player1's RGBY code on attempt 3
        # Round 2: Player1 breaks Player2's POPO code on attempt 1
        # Round 3: Player2 fails to break Player1's POPO code
        guesses_p1 = [[Code(['P', 'O', 'P', 'O'])]]  # Round 2: correct on first try
        guesses_p2 = [
            [Code(['R', 'R', 'R', 'R']), Code(['R', 'R', 'R', 'R']), Code(['R', 'G', 'B', 'Y'])],  # Round 1: 3 attempts
            [Code(['R', 'G', 'B', 'Y'])] * 10  # Round 3: never breaks (wrong code)
        ]
        
        player1 = MockPlayer("Player1", codes_to_make=codes_p1, guesses=guesses_p1)
        player2 = MockPlayer("Player2", codes_to_make=codes_p2, guesses=guesses_p2)
        
        engine = GameEngine(settings, player1, player2)
        result = engine.run()
        
        # Round 1: Player1 maker, Player2 breaker (3 attempts) = 7 points to Player1
        # Round 2: Player2 maker, Player1 breaker (1 attempt) = 9 points to Player2
        # Round 3: Player1 maker, Player2 breaker (never breaks) = 10 points to Player1
        
        assert result.final_scores["Player1"] == 17  # 7 + 10
        assert result.final_scores["Player2"] == 9
        assert result.winner == "Player1"
    
    def test_tie_game(self):
        """Test when game ends in a tie."""
        settings = GameSettings(num_rounds=2, code_length=4, max_attempts=10)
        
        secret = Code(['R', 'G', 'B', 'Y'])
        correct_guess = Code(['R', 'G', 'B', 'Y'])
        
        player1 = MockPlayer("Player1", codes_to_make=[secret], guesses=[[correct_guess]])
        player2 = MockPlayer("Player2", codes_to_make=[secret], guesses=[[correct_guess]])
        
        engine = GameEngine(settings, player1, player2)
        result = engine.run()
        
        # Both should score 9 points (broken on first attempt)
        assert result.final_scores["Player1"] == 9
        assert result.final_scores["Player2"] == 9
        assert result.winner is None  # Tie
