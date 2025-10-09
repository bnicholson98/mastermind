"""Tests for Display class."""

import pytest
from io import StringIO
from unittest.mock import patch

from mastermind.ui.display import Display
from mastermind.ui.colors import ColorSet
from mastermind.config.settings import GameSettings, RoundResult, GuessResult
from mastermind.game.code import Code
from mastermind.game.feedback import Feedback
from mastermind.game.score import ScoreBoard


class TestDisplay:
    """Test Display class."""
    
    def test_display_initialization(self):
        """Test display initializes correctly."""
        display = Display()
        assert display.color_set is not None
        assert display.use_emoji is True
        assert display.use_ansi is True
    
    def test_show_welcome(self, capsys):
        """Test welcome message displays."""
        display = Display()
        display.show_welcome()
        
        captured = capsys.readouterr()
        assert "MASTERMIND" in captured.out
        assert "Welcome" in captured.out
    
    def test_show_game_settings(self, capsys):
        """Test settings display."""
        display = Display()
        settings = GameSettings(code_length=4, num_colors=6, max_attempts=10)
        
        display.show_game_settings(settings)
        
        captured = capsys.readouterr()
        assert "Code Length: 4" in captured.out
        assert "Available Colors: 6" in captured.out
        assert "Max Attempts: 10" in captured.out
    
    def test_show_round_header(self, capsys):
        """Test round header display."""
        display = Display()
        display.show_round_header(1, 3, "Player1", "Player2")
        
        captured = capsys.readouterr()
        assert "ROUND 1 / 3" in captured.out
        assert "Code Maker: Player1" in captured.out
        assert "Code Breaker: Player2" in captured.out
    
    def test_show_guess_result(self, capsys):
        """Test guess result display."""
        display = Display(use_emoji=False, use_ansi=False)  # Simpler output for testing
        
        guess = Code(['R', 'G', 'B', 'Y'])
        feedback = Feedback(2, 1)
        
        display.show_guess_result(1, guess, feedback)
        
        captured = capsys.readouterr()
        assert "Attempt  1:" in captured.out
        assert "R G B Y" in captured.out
        assert "●●○" in captured.out
    
    def test_show_history(self, capsys):
        """Test history display."""
        display = Display(use_emoji=False, use_ansi=False)
        
        history = [
            GuessResult(Code(['R', 'G', 'B', 'Y']), Feedback(1, 1), 1),
            GuessResult(Code(['R', 'G', 'Y', 'B']), Feedback(2, 2), 2),
        ]
        
        display.show_history(history)
        
        captured = capsys.readouterr()
        assert "Guess History:" in captured.out
        assert "Attempt  1:" in captured.out
        assert "Attempt  2:" in captured.out
    
    def test_show_round_result_broken(self, capsys):
        """Test round result when code is broken."""
        display = Display(use_emoji=False, use_ansi=False)
        
        result = RoundResult(
            round_number=1,
            code_maker="Player1",
            code_breaker="Player2",
            secret_code=Code(['R', 'G', 'B', 'Y']),
            guess_history=[],
            code_broken=True,
            attempts_used=3,
            points_awarded=7
        )
        
        display.show_round_result(result)
        
        captured = capsys.readouterr()
        assert "CODE BROKEN" in captured.out
        assert "3 attempts" in captured.out
        assert "Secret Code was: R G B Y" in captured.out
        assert "Points awarded to Player1: 7" in captured.out
    
    def test_show_final_scores(self, capsys):
        """Test final scores display."""
        display = Display()
        scoreboard = ScoreBoard()
        scoreboard.add_round_score("Player1", 3, 10, True)
        scoreboard.add_round_score("Player2", 5, 10, True)
        
        display.show_final_scores(scoreboard)
        
        captured = capsys.readouterr()
        assert "FINAL SCORES" in captured.out
        assert "Player1: 3 points" in captured.out
        assert "Player2: 5 points" in captured.out
        assert "WINNER: Player2" in captured.out  # Player2 has more points now
    
    def test_show_colors(self, capsys):
        """Test color display."""
        display = Display(use_emoji=False, use_ansi=False)
        display.show_colors()
        
        captured = capsys.readouterr()
        assert "Available Colors:" in captured.out
        assert "R = R (Red)" in captured.out
        assert "G = G (Green)" in captured.out
