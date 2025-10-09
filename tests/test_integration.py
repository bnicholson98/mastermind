"""Integration tests for complete game flow."""

from typing import List
from unittest.mock import Mock, patch

from mastermind.game.engine import GameEngine
from mastermind.game.code import Code, CodeGenerator
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.players.base import Player
from mastermind.players.human import HumanPlayer


class MockPlayer(Player):
    """Mock player for testing with predefined behaviors."""
    
    def __init__(self, name: str, codes_to_make: List[Code] = None, guesses: List[List[Code]] = None):
        """Initialize mock player.
        
        Args:
            name: Player name
            codes_to_make: List of codes to create (one per round as maker)
            guesses: List of guess sequences (one list per round as breaker)
        """
        super().__init__(name)
        self.codes_to_make = codes_to_make or []
        self.guesses = guesses or []
        self.code_index = 0
        self.guess_round = 0
        self.guess_attempt = 0
    
    def make_code(self, settings: GameSettings) -> Code:
        """Return predefined code."""
        if self.code_index < len(self.codes_to_make):
            code = self.codes_to_make[self.code_index]
            self.code_index += 1
            return code
        return CodeGenerator.generate_random(
            settings.code_length,
            ['R', 'G', 'B', 'Y', 'P', 'O'][:settings.num_colors],
            settings.allow_duplicates
        )
    
    def make_guess(self, attempt: int, history: List[GuessResult], settings: GameSettings) -> Code:
        """Return predefined guess."""
        if attempt == 1:
            self.guess_attempt = 0
        
        if self.guess_round < len(self.guesses) and self.guess_attempt < len(self.guesses[self.guess_round]):
            guess = self.guesses[self.guess_round][self.guess_attempt]
            self.guess_attempt += 1
            if self.guess_attempt >= len(self.guesses[self.guess_round]):
                self.guess_round += 1
            return guess
        
        return CodeGenerator.generate_random(
            settings.code_length,
            ['R', 'G', 'B', 'Y', 'P', 'O'][:settings.num_colors],
            settings.allow_duplicates
        )


class TestIntegration:
    """Integration tests for complete game scenarios."""
    
    @patch('builtins.print')  # Suppress print output during tests
    def test_complete_game_flow(self, mock_print):
        """Test a complete multi-round game with various scenarios.
        
        This test covers:
        - Multiple rounds with role switching
        - Perfect guesses (first attempt)
        - Failed guesses (max attempts)
        - Multiple attempt guesses
        - Scoreboard accumulation
        - Winner determination
        """
        settings = GameSettings(num_rounds=2, code_length=4, max_attempts=10)  # 2 rounds = 4 games
        
        # Set up game scenarios
        codes_p1 = [
            Code(['R', 'G', 'B', 'Y']),  # Round 1
            Code(['P', 'O', 'P', 'O']),  # Round 3
        ]
        codes_p2 = [
            Code(['R', 'R', 'G', 'G']),  # Round 2
            Code(['Y', 'Y', 'B', 'B']),  # Round 4
        ]
        
        # Round 1 Game 1: Player2 breaks in 3 attempts (3 pts to P1)
        # Round 1 Game 2: Player1 breaks in 1 attempt (1 pt to P2)
        # Round 2 Game 1: Player2 never breaks (11 pts to P1)
        # Round 2 Game 2: Player1 breaks in 5 attempts (5 pts to P2)
        guesses_p1 = [
            [Code(['R', 'R', 'G', 'G'])],  # Round 2: instant
            [Code(['Y', 'B', 'Y', 'B'])] + [Code(['Y', 'Y', 'B', 'Y'])] * 3 + [Code(['Y', 'Y', 'B', 'B'])],  # Round 4: 5 attempts
        ]
        guesses_p2 = [
            [Code(['R', 'G', 'Y', 'B']), Code(['R', 'Y', 'B', 'G']), Code(['R', 'G', 'B', 'Y'])],  # Round 1: 3 attempts
            [Code(['R', 'R', 'R', 'R'])] * 10,  # Round 3: fails
        ]
        
        player1 = MockPlayer("Player1", codes_to_make=codes_p1, guesses=guesses_p1)
        player2 = MockPlayer("Player2", codes_to_make=codes_p2, guesses=guesses_p2)
        
        engine = GameEngine(settings, player1, player2)
        result = engine.run()
        
        # Verify round count (2 rounds * 2 games each = 4 total games)
        assert len(result.rounds) == 4
        
        # Verify role switching
        assert result.rounds[0].code_maker == "Player1"
        assert result.rounds[0].code_breaker == "Player2"
        assert result.rounds[1].code_maker == "Player2"
        assert result.rounds[1].code_breaker == "Player1"
        assert result.rounds[2].code_maker == "Player1"
        assert result.rounds[3].code_maker == "Player2"
        
        # Verify round outcomes
        assert result.rounds[0].code_broken is True
        assert result.rounds[0].attempts_used == 3
        assert result.rounds[0].points_awarded == 3
        
        assert result.rounds[1].code_broken is True
        assert result.rounds[1].attempts_used == 1
        assert result.rounds[1].points_awarded == 1
        
        assert result.rounds[2].code_broken is False
        assert result.rounds[2].attempts_used == 10
        assert result.rounds[2].points_awarded == 11
        
        assert result.rounds[3].code_broken is True
        assert result.rounds[3].attempts_used == 5
        assert result.rounds[3].points_awarded == 5
        
        # Verify final scores
        assert result.final_scores["Player1"] == 14  # 3 + 11
        assert result.final_scores["Player2"] == 6   # 1 + 5
        assert result.winner == "Player1"
    
    @patch('builtins.print')  # Suppress print output
    def test_human_player_integration(self, mock_print):
        """Test that HumanPlayer works with the game engine."""
        # Create mocked human players
        mock_input1 = Mock()
        mock_input1.get_code.side_effect = [
            Code(['R', 'G', 'B', 'Y']),  # Secret code for round 1 (as maker)
            Code(['P', 'O', 'P', 'O']),  # Guess for round 2 (as breaker - correct!)
        ]
        mock_input1.press_enter_to_continue = Mock()
        
        mock_input2 = Mock()
        mock_input2.get_code.side_effect = [
            Code(['R', 'G', 'B', 'Y']),  # Guess for round 1 (as breaker - correct!)
            Code(['P', 'O', 'P', 'O']),  # Secret code for round 2 (as maker)
        ]
        mock_input2.press_enter_to_continue = Mock()
        
        mock_display = Mock()
        
        player1 = HumanPlayer("Alice", mock_input1, mock_display)
        player2 = HumanPlayer("Bob", mock_input2, mock_display)
        
        settings = GameSettings(num_rounds=1, code_length=4, max_attempts=10)  # 1 round = 2 games
        engine = GameEngine(settings, player1, player2)
        
        result = engine.run()
        
        # Both players should get 1 point (correct on first try)
        assert len(result.rounds) == 2  # 1 round * 2 games
        assert result.rounds[0].code_broken is True
        assert result.rounds[1].code_broken is True
        assert result.final_scores["Alice"] == 1
        assert result.final_scores["Bob"] == 1
        assert result.winner is None  # Tie
