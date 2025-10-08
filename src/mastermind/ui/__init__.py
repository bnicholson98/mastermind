"""User interface components for terminal display.

This package handles all terminal I/O:
- Display formatting and layout
- Color rendering
- User input handling
- Message templates
"""

from mastermind.ui.display import Display
from mastermind.ui.colors import Color, ColorSet
from mastermind.ui.input import InputHandler

__all__ = [
    "Display",
    "Color",
    "ColorSet",
    "InputHandler",
]
