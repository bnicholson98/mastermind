"""Code generation, validation, and representation."""

import random
from typing import List


class Code:
    """Represents a secret code or guess in Mastermind."""
    
    def __init__(self, pegs: List[str]):
        """Initialize a code with a list of color symbols.
        
        Args:
            pegs: List of color symbols (e.g., ['R', 'G', 'B', 'Y'])
        """
        self.pegs = [p.upper() for p in pegs]
    
    def __eq__(self, other: object) -> bool:
        """Check equality with another Code."""
        if not isinstance(other, Code):
            return False
        return self.pegs == other.pegs
    
    def __len__(self) -> int:
        """Return the length of the code."""
        return len(self.pegs)
    
    def __repr__(self) -> str:
        """Return string representation."""
        return f"Code({self.pegs})"
    
    def __str__(self) -> str:
        """Return string representation for display."""
        return ''.join(self.pegs)
    
    def __getitem__(self, index: int) -> str:
        """Allow indexing into the code."""
        return self.pegs[index]


class CodeGenerator:
    """Factory for creating codes."""
    
    @staticmethod
    def generate_random(length: int, colors: List[str], allow_duplicates: bool = True) -> Code:
        """Generate a random code.
        
        Args:
            length: Number of pegs in the code
            colors: Available color symbols
            allow_duplicates: Whether colors can repeat
            
        Returns:
            A randomly generated Code
            
        Raises:
            ValueError: If parameters are invalid
        """
        if length <= 0:
            raise ValueError("Code length must be positive")
        if len(colors) == 0:
            raise ValueError("Must have at least one color")
        if not allow_duplicates and length > len(colors):
            raise ValueError(f"Cannot create code of length {length} without duplicates from {len(colors)} colors")
        
        if allow_duplicates:
            pegs = [random.choice(colors) for _ in range(length)]
        else:
            pegs = random.sample(colors, length)
        
        return Code(pegs)
    
    @staticmethod
    def from_string(code_str: str) -> Code:
        """Create a code from a string.
        
        Args:
            code_str: String representation (e.g., "RGBY")
            
        Returns:
            A Code object
        """
        return Code(list(code_str))
    
    @staticmethod
    def validate(code: Code, available_colors: List[str], allow_duplicates: bool = True) -> bool:
        """Validate a code against game settings.
        
        Args:
            code: The code to validate
            available_colors: List of valid color symbols
            allow_duplicates: Whether duplicates are allowed
            
        Returns:
            True if valid, False otherwise
        """
        # Check all colors are valid
        available_upper = [c.upper() for c in available_colors]
        for peg in code.pegs:
            if peg not in available_upper:
                return False
        
        # Check for duplicates if not allowed
        if not allow_duplicates and len(code.pegs) != len(set(code.pegs)):
            return False
        
        return True
