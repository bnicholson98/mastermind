"""Tests for Color and ColorSet classes."""

import pytest
from mastermind.ui.colors import Color, ColorSet


class TestColor:
    """Test Color class."""
    
    def test_creation(self):
        """Test color creation."""
        color = Color('R', 'Red', '\033[91m', '🔴')
        assert color.symbol == 'R'
        assert color.name == 'Red'
        assert color.ansi_code == '\033[91m'
        assert color.emoji == '🔴'
    
    def test_render_symbol_only(self):
        """Test rendering without emoji or ANSI."""
        color = Color('R', 'Red', '\033[91m', '🔴')
        assert color.render(use_emoji=False, use_ansi=False) == 'R'
    
    def test_render_with_ansi(self):
        """Test rendering with ANSI codes."""
        color = Color('R', 'Red', '\033[91m', '🔴')
        result = color.render(use_emoji=False, use_ansi=True)
        assert 'R' in result
        assert '\033[91m' in result
        assert '\033[0m' in result  # Reset code


class TestColorSet:
    """Test ColorSet class."""
    
    def test_default_colorset(self):
        """Test default color set creation."""
        colorset = ColorSet.default()
        assert len(colorset) == 6
        symbols = colorset.get_symbols()
        assert 'R' in symbols
        assert 'G' in symbols
        assert 'B' in symbols
        assert 'Y' in symbols
        assert 'P' in symbols
        assert 'O' in symbols
    
    def test_get_by_symbol(self):
        """Test getting color by symbol."""
        colorset = ColorSet.default()
        
        red = colorset.get_by_symbol('R')
        assert red is not None
        assert red.name == 'Red'
        
        # Case insensitive
        red_lower = colorset.get_by_symbol('r')
        assert red_lower is not None
        assert red_lower.name == 'Red'
        
        # Non-existent
        none_color = colorset.get_by_symbol('Z')
        assert none_color is None
    
    def test_render_symbol(self):
        """Test rendering a symbol."""
        colorset = ColorSet.default()
        
        # Valid symbol
        rendered = colorset.render('R', use_emoji=False, use_ansi=False)
        assert rendered == 'R'
        
        # Invalid symbol returns unchanged
        rendered = colorset.render('Z', use_emoji=False, use_ansi=False)
        assert rendered == 'Z'
    
    def test_custom_colorset(self):
        """Test creating custom color set."""
        colors = [
            Color('X', 'Test1', '\033[91m', '⭐'),
            Color('Y', 'Test2', '\033[92m', '🌟'),
        ]
        colorset = ColorSet(colors)
        
        assert len(colorset) == 2
        assert colorset.get_by_symbol('X').name == 'Test1'
        assert colorset.get_by_symbol('Y').name == 'Test2'
