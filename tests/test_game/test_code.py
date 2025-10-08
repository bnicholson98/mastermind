"""Tests for Code and CodeGenerator classes."""

import pytest
from mastermind.game.code import Code, CodeGenerator


class TestCode:
    """Test Code class."""
    
    def test_creation(self):
        """Test basic code creation."""
        code = Code(['R', 'G', 'B', 'Y'])
        assert len(code) == 4
        assert code[0] == 'R'
        assert code[3] == 'Y'
    
    def test_uppercase_conversion(self):
        """Test that colors are converted to uppercase."""
        code = Code(['r', 'g', 'b', 'y'])
        assert code.pegs == ['R', 'G', 'B', 'Y']
    
    def test_equality(self):
        """Test code equality."""
        code1 = Code(['R', 'G', 'B', 'Y'])
        code2 = Code(['R', 'G', 'B', 'Y'])
        code3 = Code(['R', 'G', 'Y', 'B'])
        
        assert code1 == code2
        assert code1 != code3
        assert code1 != "RGBY"  # Different type
    
    def test_string_representation(self):
        """Test string conversion."""
        code = Code(['R', 'G', 'B', 'Y'])
        assert str(code) == 'RGBY'


class TestCodeGenerator:
    """Test CodeGenerator class."""
    
    def test_from_string(self):
        """Test creating code from string."""
        code = CodeGenerator.from_string("RGBY")
        assert len(code) == 4
        assert code.pegs == ['R', 'G', 'B', 'Y']
    
    def test_generate_random_with_duplicates(self):
        """Test random generation with duplicates allowed."""
        colors = ['R', 'G', 'B']
        code = CodeGenerator.generate_random(4, colors, allow_duplicates=True)
        assert len(code) == 4
        for peg in code.pegs:
            assert peg in colors
    
    def test_generate_random_without_duplicates(self):
        """Test random generation without duplicates."""
        colors = ['R', 'G', 'B', 'Y', 'P', 'O']
        code = CodeGenerator.generate_random(4, colors, allow_duplicates=False)
        assert len(code) == 4
        assert len(set(code.pegs)) == 4  # All unique
        for peg in code.pegs:
            assert peg in colors
    
    def test_generate_random_invalid_params(self):
        """Test error handling for invalid parameters."""
        colors = ['R', 'G', 'B']
        
        with pytest.raises(ValueError):
            CodeGenerator.generate_random(0, colors)
        
        with pytest.raises(ValueError):
            CodeGenerator.generate_random(4, [])
        
        with pytest.raises(ValueError):
            CodeGenerator.generate_random(5, colors, allow_duplicates=False)
    
    def test_validate_valid_code(self):
        """Test validation of valid codes."""
        code = Code(['R', 'G', 'B', 'Y'])
        colors = ['R', 'G', 'B', 'Y', 'P', 'O']
        
        assert CodeGenerator.validate(code, colors, allow_duplicates=True)
    
    def test_validate_invalid_color(self):
        """Test validation rejects invalid colors."""
        code = Code(['R', 'G', 'X', 'Y'])
        colors = ['R', 'G', 'B', 'Y']
        
        assert not CodeGenerator.validate(code, colors)
    
    def test_validate_duplicates_not_allowed(self):
        """Test validation rejects duplicates when not allowed."""
        code = Code(['R', 'R', 'B', 'Y'])
        colors = ['R', 'G', 'B', 'Y']
        
        assert not CodeGenerator.validate(code, colors, allow_duplicates=False)
        assert CodeGenerator.validate(code, colors, allow_duplicates=True)
