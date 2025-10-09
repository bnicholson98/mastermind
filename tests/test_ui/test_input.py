"""Tests for InputHandler class."""

import pytest
from unittest.mock import patch
from mastermind.ui.input import InputHandler
from mastermind.config.settings import GameSettings
from mastermind.ui.colors import ColorSet


class TestInputHandler:
    """Test InputHandler class."""
    
    def test_validate_code_input_valid(self, capsys):
        """Test validation of valid code."""
        handler = InputHandler()
        settings = GameSettings(code_length=4, num_colors=6)
        
        assert handler.validate_code_input("RGBY", settings) is True
        captured = capsys.readouterr()
        assert captured.out == ""  # No error message
    
    def test_validate_code_input_wrong_length(self, capsys):
        """Test validation rejects wrong length."""
        handler = InputHandler()
        settings = GameSettings(code_length=4)
        
        assert handler.validate_code_input("RGB", settings) is False
        captured = capsys.readouterr()
        assert "must be exactly 4 colors long" in captured.out
        
        assert handler.validate_code_input("RGBYP", settings) is False
        captured = capsys.readouterr()
        assert "must be exactly 4 colors long" in captured.out
    
    def test_validate_code_input_invalid_color(self, capsys):
        """Test validation rejects invalid colors."""
        handler = InputHandler()
        settings = GameSettings(code_length=4, num_colors=4)  # Only R,G,B,Y available
        
        assert handler.validate_code_input("RGBZ", settings) is False
        captured = capsys.readouterr()
        assert "'Z' is not a valid color" in captured.out
    
    def test_validate_code_input_duplicates_not_allowed(self, capsys):
        """Test validation rejects duplicates when not allowed."""
        handler = InputHandler()
        settings = GameSettings(code_length=4, allow_duplicates=False)
        
        assert handler.validate_code_input("RRBY", settings) is False
        captured = capsys.readouterr()
        assert "Duplicate colors are not allowed" in captured.out
    
    def test_validate_code_input_duplicates_allowed(self, capsys):
        """Test validation allows duplicates when permitted."""
        handler = InputHandler()
        settings = GameSettings(code_length=4, allow_duplicates=True)
        
        assert handler.validate_code_input("RRBY", settings) is True
        captured = capsys.readouterr()
        assert captured.out == ""
    
    @patch('builtins.input', side_effect=['RGBY'])
    def test_get_code_valid_first_try(self, mock_input):
        """Test getting valid code on first try."""
        handler = InputHandler()
        settings = GameSettings(code_length=4)
        
        code = handler.get_code(settings)
        assert code.pegs == ['R', 'G', 'B', 'Y']
        assert mock_input.call_count == 1
    
    @patch('builtins.input', side_effect=['RGB', 'RGBY'])
    def test_get_code_retry_on_invalid(self, mock_input, capsys):
        """Test retry on invalid input."""
        handler = InputHandler()
        settings = GameSettings(code_length=4)
        
        code = handler.get_code(settings)
        assert code.pegs == ['R', 'G', 'B', 'Y']
        assert mock_input.call_count == 2
        
        captured = capsys.readouterr()
        assert "must be exactly 4 colors long" in captured.out
    
    @patch('builtins.input', side_effect=['r g b y'])
    def test_get_code_handles_spaces_and_lowercase(self, mock_input):
        """Test input handles spaces and lowercase."""
        handler = InputHandler()
        settings = GameSettings(code_length=4)
        
        code = handler.get_code(settings)
        assert code.pegs == ['R', 'G', 'B', 'Y']
    
    @patch('builtins.input', side_effect=['2'])
    def test_get_menu_choice_valid(self, mock_input, capsys):
        """Test getting valid menu choice."""
        handler = InputHandler()
        options = ["Option 1", "Option 2", "Option 3"]
        
        choice = handler.get_menu_choice(options)
        assert choice == 1  # 0-based index
        
        captured = capsys.readouterr()
        assert "1. Option 1" in captured.out
        assert "2. Option 2" in captured.out
        assert "3. Option 3" in captured.out
    
    @patch('builtins.input', side_effect=['5', '0', 'abc', '2'])
    def test_get_menu_choice_retry_invalid(self, mock_input, capsys):
        """Test menu choice retries on invalid input."""
        handler = InputHandler()
        options = ["Option 1", "Option 2"]
        
        choice = handler.get_menu_choice(options)
        assert choice == 1
        assert mock_input.call_count == 4
        
        captured = capsys.readouterr()
        assert "between 1 and 2" in captured.out
        assert "valid number" in captured.out
    
    @patch('builtins.input', side_effect=['y'])
    def test_get_yes_no_yes(self, mock_input):
        """Test yes/no prompt with yes."""
        handler = InputHandler()
        result = handler.get_yes_no("Continue?")
        assert result is True
    
    @patch('builtins.input', side_effect=['n'])
    def test_get_yes_no_no(self, mock_input):
        """Test yes/no prompt with no."""
        handler = InputHandler()
        result = handler.get_yes_no("Continue?")
        assert result is False
    
    @patch('builtins.input', side_effect=['maybe', 'yes'])
    def test_get_yes_no_retry(self, mock_input, capsys):
        """Test yes/no retry on invalid."""
        handler = InputHandler()
        result = handler.get_yes_no("Continue?")
        assert result is True
        assert mock_input.call_count == 2
        
        captured = capsys.readouterr()
        assert "Please enter 'y' for yes or 'n' for no" in captured.out
