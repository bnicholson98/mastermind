"""Tests for HumanPlayer class."""

from unittest.mock import Mock, patch, call

from mastermind.players.human import HumanPlayer
from mastermind.game.code import Code
from mastermind.config.settings import GameSettings, GuessResult
from mastermind.game.feedback import Feedback


class TestHumanPlayer:
    """Test HumanPlayer class."""
    
    def test_initialization(self):
        """Test player initialization."""
        player = HumanPlayer("Test Player")
        assert player.name == "Test Player"
        assert player.input_handler is not None
        assert player.display is not None
    
    @patch('builtins.print')
    def test_make_code(self, mock_print):
        """Test making a secret code."""
        mock_input_handler = Mock()
        mock_input_handler.get_code.return_value = Code(['R', 'G', 'B', 'Y'])
        mock_input_handler.press_enter_to_continue = Mock()
        
        mock_display = Mock()
        
        player = HumanPlayer("Alice", mock_input_handler, mock_display)
        settings = GameSettings()
        
        code = player.make_code(settings)
        
        assert code.pegs == ['R', 'G', 'B', 'Y']
        mock_display.show_colors.assert_called_once()
        mock_display.clear_screen.assert_called_once()
        mock_input_handler.get_code.assert_called_once_with(settings)
    
    @patch('builtins.print')
    def test_make_guess_no_history(self, mock_print):
        """Test making a guess with no history."""
        mock_input_handler = Mock()
        mock_input_handler.get_code.return_value = Code(['P', 'O', 'P', 'O'])
        
        mock_display = Mock()
        
        player = HumanPlayer("Bob", mock_input_handler, mock_display)
        settings = GameSettings()
        
        guess = player.make_guess(1, [], settings)
        
        assert guess.pegs == ['P', 'O', 'P', 'O']
        mock_display.show_colors.assert_called_once()
        mock_display.show_history.assert_not_called()  # No history to show
    
    @patch('builtins.print')
    def test_make_guess_with_history(self, mock_print):
        """Test making a guess with history."""
        mock_input_handler = Mock()
        mock_input_handler.get_code.return_value = Code(['R', 'G', 'B', 'Y'])
        
        mock_display = Mock()
        
        player = HumanPlayer("Bob", mock_input_handler, mock_display)
        settings = GameSettings()
        
        history = [
            GuessResult(Code(['P', 'O', 'P', 'O']), Feedback(0, 0), 1),
        ]
        
        guess = player.make_guess(2, history, settings)
        
        assert guess.pegs == ['R', 'G', 'B', 'Y']
        mock_display.show_history.assert_called_once_with(history)
        mock_display.show_colors.assert_called_once()
