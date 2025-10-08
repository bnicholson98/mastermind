"""Tests for ScoreBoard class."""

import pytest
from mastermind.game.score import ScoreBoard


class TestScoreBoard:
    """Test ScoreBoard class."""
    
    def test_initial_state(self):
        """Test scoreboard starts empty."""
        board = ScoreBoard()
        assert board.get_score("Player1") == 0
        assert board.get_all_scores() == {}
    
    def test_add_score_code_broken(self):
        """Test scoring when code is broken."""
        board = ScoreBoard()
        
        # Broken on attempt 3 out of 10: 10 - 3 = 7 points
        points = board.add_round_score("Player1", attempts_used=3, 
                                       max_attempts=10, code_broken=True)
        assert points == 7
        assert board.get_score("Player1") == 7
    
    def test_add_score_code_not_broken(self):
        """Test scoring when code is not broken."""
        board = ScoreBoard()
        
        points = board.add_round_score("Player1", attempts_used=10, 
                                       max_attempts=10, code_broken=False)
        assert points == 10
        assert board.get_score("Player1") == 10
    
    def test_add_score_first_attempt(self):
        """Test scoring when broken on first attempt (0 points)."""
        board = ScoreBoard()
        
        points = board.add_round_score("Player1", attempts_used=1, 
                                       max_attempts=10, code_broken=True)
        assert points == 9
        assert board.get_score("Player1") == 9
    
    def test_multiple_rounds(self):
        """Test accumulating score across rounds."""
        board = ScoreBoard()
        
        board.add_round_score("Player1", 3, 10, True)  # 7 points
        board.add_round_score("Player1", 5, 10, True)  # 5 points
        
        assert board.get_score("Player1") == 12
    
    def test_multiple_players(self):
        """Test tracking multiple players."""
        board = ScoreBoard()
        
        board.add_round_score("Player1", 3, 10, True)  # 7 points
        board.add_round_score("Player2", 5, 10, True)  # 5 points
        board.add_round_score("Player1", 10, 10, False)  # 10 points
        
        assert board.get_score("Player1") == 17
        assert board.get_score("Player2") == 5
    
    def test_get_winner_clear(self):
        """Test getting winner when there's a clear winner."""
        board = ScoreBoard()
        
        board.add_round_score("Player1", 3, 10, True)  # 7 points
        board.add_round_score("Player2", 5, 10, True)  # 5 points
        
        assert board.get_winner() == "Player1"
    
    def test_get_winner_tie(self):
        """Test getting winner when there's a tie."""
        board = ScoreBoard()
        
        board.add_round_score("Player1", 5, 10, True)  # 5 points
        board.add_round_score("Player2", 5, 10, True)  # 5 points
        
        assert board.get_winner() is None  # Tie returns None
    
    def test_get_winner_empty(self):
        """Test getting winner from empty scoreboard."""
        board = ScoreBoard()
        assert board.get_winner() is None
    
    def test_get_all_scores(self):
        """Test getting all scores."""
        board = ScoreBoard()
        
        board.add_round_score("Player1", 3, 10, True)
        board.add_round_score("Player2", 5, 10, True)
        
        scores = board.get_all_scores()
        assert scores == {"Player1": 7, "Player2": 5}
        
        # Ensure returned dict is a copy
        scores["Player3"] = 100
        assert board.get_score("Player3") == 0
