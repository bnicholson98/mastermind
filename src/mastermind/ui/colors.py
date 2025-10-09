"""Color definitions and rendering for terminal display."""

from dataclasses import dataclass
from typing import List, Dict, Optional
import sys


@dataclass
class Color:
    """Represents a color in the game."""
    
    symbol: str
    name: str
    ansi_code: str
    emoji: str
    
    def render(self, use_emoji: bool = True, use_ansi: bool = True) -> str:
        """Render the color for display.
        
        Args:
            use_emoji: Whether to use emoji (if supported)
            use_ansi: Whether to use ANSI color codes
            
        Returns:
            Rendered string representation
        """
        if use_emoji and self._emoji_supported():
            return self.emoji
        elif use_ansi:
            return f"{self.ansi_code}{self.symbol}\033[0m"
        else:
            return self.symbol
    
    def _emoji_supported(self) -> bool:
        """Check if terminal supports emoji."""
        # Simple heuristic - can be improved
        return sys.platform != 'win32' or 'WT_SESSION' in os.environ  # Windows Terminal
        

import os  # Import after class definition to avoid issues


class ColorSet:
    """Collection of available colors."""
    
    def __init__(self, colors: List[Color]):
        """Initialize with list of colors.
        
        Args:
            colors: List of Color objects
        """
        self.colors = colors
        self._by_symbol: Dict[str, Color] = {c.symbol.upper(): c for c in colors}
    
    def get_by_symbol(self, symbol: str) -> Optional[Color]:
        """Get color by its symbol.
        
        Args:
            symbol: Single character symbol
            
        Returns:
            Color object or None if not found
        """
        return self._by_symbol.get(symbol.upper())
    
    def get_symbols(self) -> List[str]:
        """Get list of all color symbols.
        
        Returns:
            List of uppercase symbols
        """
        return list(self._by_symbol.keys())
    
    def render(self, symbol: str, use_emoji: bool = True, use_ansi: bool = True) -> str:
        """Render a color symbol.
        
        Args:
            symbol: Color symbol to render
            use_emoji: Whether to use emoji
            use_ansi: Whether to use ANSI codes
            
        Returns:
            Rendered string or original symbol if not found
        """
        color = self.get_by_symbol(symbol)
        if color:
            return color.render(use_emoji, use_ansi)
        return symbol
    
    @classmethod
    def default(cls) -> 'ColorSet':
        """Create default color set.
        
        Returns:
            ColorSet with standard 6 colors
        """
        colors = [
            Color('R', 'Red', '\033[91m', '🔴'),
            Color('G', 'Green', '\033[92m', '🟢'),
            Color('B', 'Blue', '\033[94m', '🔵'),
            Color('Y', 'Yellow', '\033[93m', '🟡'),
            Color('P', 'Purple', '\033[95m', '🟣'),
            Color('O', 'Orange', '\033[33m', '🟠'),  # Using yellow-ish for orange
        ]
        return cls(colors)
    
    def __len__(self) -> int:
        """Return number of colors."""
        return len(self.colors)
