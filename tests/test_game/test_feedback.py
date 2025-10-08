"""Tests for Feedback and FeedbackCalculator classes."""

import pytest
from mastermind.game.code import Code
from mastermind.game.feedback import Feedback, FeedbackCalculator


class TestFeedback:
    """Test Feedback class."""
    
    def test_creation(self):
        """Test feedback creation."""
        feedback = Feedback(2, 1)
        assert feedback.black_pegs == 2
        assert feedback.white_pegs == 1
    
    def test_is_correct(self):
        """Test checking if guess is completely correct."""
        assert Feedback(4, 0).is_correct(4)
        assert not Feedback(3, 1).is_correct(4)
        assert not Feedback(0, 4).is_correct(4)
    
    def test_equality(self):
        """Test feedback equality."""
        f1 = Feedback(2, 1)
        f2 = Feedback(2, 1)
        f3 = Feedback(1, 2)
        
        assert f1 == f2
        assert f1 != f3
    
    def test_string_representation(self):
        """Test string display."""
        feedback = Feedback(2, 1)
        assert str(feedback) == '●●○'


class TestFeedbackCalculator:
    """Test FeedbackCalculator - CRITICAL TESTS."""
    
    def test_all_correct(self):
        """Test when all pegs are correct."""
        secret = Code(['R', 'G', 'B', 'Y'])
        guess = Code(['R', 'G', 'B', 'Y'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 4
        assert feedback.white_pegs == 0
    
    def test_all_wrong(self):
        """Test when no pegs match."""
        secret = Code(['R', 'G', 'B', 'Y'])
        guess = Code(['P', 'O', 'P', 'O'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 0
        assert feedback.white_pegs == 0
    
    def test_all_white(self):
        """Test when all colors present but wrong positions."""
        secret = Code(['R', 'G', 'B', 'Y'])
        guess = Code(['Y', 'B', 'G', 'R'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 0
        assert feedback.white_pegs == 4
    
    def test_mixed_feedback(self):
        """Test mixed black and white pegs."""
        secret = Code(['R', 'G', 'B', 'Y'])
        guess = Code(['R', 'B', 'G', 'Y'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 2  # R and Y in correct positions
        assert feedback.white_pegs == 2  # G and B in wrong positions
    
    def test_duplicates_in_secret(self):
        """Test with duplicate colors in secret."""
        secret = Code(['R', 'R', 'G', 'B'])
        guess = Code(['R', 'G', 'B', 'Y'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 1  # First R matches
        assert feedback.white_pegs == 2  # G and B are present
    
    def test_duplicates_in_guess(self):
        """Test with duplicate colors in guess."""
        secret = Code(['R', 'G', 'B', 'Y'])
        guess = Code(['R', 'R', 'R', 'R'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 1  # Only first R matches
        assert feedback.white_pegs == 0  # No other R's in secret
    
    def test_duplicates_in_both(self):
        """Test with duplicates in both secret and guess."""
        secret = Code(['R', 'R', 'G', 'B'])
        guess = Code(['R', 'G', 'R', 'Y'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 1  # First R matches position
        assert feedback.white_pegs == 2  # Second R and G match colors
    
    def test_partial_duplicate_match(self):
        """Test complex duplicate scenario."""
        secret = Code(['R', 'R', 'B', 'Y'])
        guess = Code(['R', 'B', 'R', 'G'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 1  # First R matches
        assert feedback.white_pegs == 2  # Second R and B are present
    
    def test_three_same_in_secret_one_in_guess(self):
        """Test edge case: many duplicates in secret, few in guess."""
        secret = Code(['R', 'R', 'R', 'G'])
        guess = Code(['R', 'G', 'B', 'Y'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 1  # First R matches position
        assert feedback.white_pegs == 1  # G is present
    
    def test_one_in_secret_three_in_guess(self):
        """Test edge case: few in secret, many in guess."""
        secret = Code(['R', 'G', 'B', 'Y'])
        guess = Code(['R', 'R', 'R', 'Y'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 2  # R and Y match positions
        assert feedback.white_pegs == 0  # Extra R's don't count
    
    def test_all_same_color_secret(self):
        """Test when secret is all same color."""
        secret = Code(['R', 'R', 'R', 'R'])
        guess = Code(['R', 'G', 'R', 'B'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 2  # Two R's in correct positions
        assert feedback.white_pegs == 0  # No more R's to match
    
    def test_symmetric_case(self):
        """Test a tricky symmetric case."""
        secret = Code(['R', 'G', 'B', 'R'])
        guess = Code(['G', 'R', 'R', 'B'])
        
        feedback = FeedbackCalculator.calculate(secret, guess)
        assert feedback.black_pegs == 0  # No exact matches
        assert feedback.white_pegs == 4  # All colors present elsewhere
