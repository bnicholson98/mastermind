"""Input handler for user interactions."""

from typing import List, Optional

from mastermind.game.code import Code, CodeGenerator
from mastermind.config.settings import GameSettings
from mastermind.ui.colors import ColorSet


class InputHandler:
    """Handles and validates user input."""
    
    def __init__(self, color_set: ColorSet = None):
        """Initialize input handler.
        
        Args:
            color_set: Available colors (defaults to standard set)
        """
        self.color_set = color_set or ColorSet.default()
    
    def get_code(self, settings: GameSettings, prompt: str = None) -> Code:
        """Get a valid code from user input.
        
        Args:
            settings: Game settings for validation
            prompt: Custom prompt message
            
        Returns:
            Valid Code object
        """
        if prompt is None:
            prompt = f"Enter {settings.code_length} colors ({', '.join(self.color_set.get_symbols()[:settings.num_colors])}): "
        
        while True:
            user_input = input(prompt).strip().upper()
            
            # Allow spaces between colors
            user_input = user_input.replace(" ", "")
            
            validation_result = self.validate_code_input(user_input, settings)
            if validation_result:
                return CodeGenerator.from_string(user_input)
            # Error message already printed by validate_code_input
    
    def validate_code_input(self, input_str: str, settings: GameSettings) -> bool:
        """Validate code input string.
        
        Args:
            input_str: User input string
            settings: Game settings
            
        Returns:
            True if valid, False otherwise (prints error message)
        """
        # Check length
        if len(input_str) != settings.code_length:
            print(f"❌ Error: Code must be exactly {settings.code_length} colors long. You entered {len(input_str)}.")
            return False
        
        # Get available colors
        available_colors = self.color_set.get_symbols()[:settings.num_colors]
        
        # Check each color is valid
        for i, color in enumerate(input_str, 1):
            if color not in available_colors:
                print(f"❌ Error: '{color}' is not a valid color. Available colors: {', '.join(available_colors)}")
                return False
        
        # Check for duplicates if not allowed
        if not settings.allow_duplicates and len(set(input_str)) != len(input_str):
            print("❌ Error: Duplicate colors are not allowed in this game.")
            return False
        
        return True
    
    def get_menu_choice(self, options: List[str], prompt: str = "Choose an option: ") -> int:
        """Get menu choice from user.
        
        Args:
            options: List of menu options to display
            prompt: Prompt for input
            
        Returns:
            Selected option index (0-based)
        """
        # Display options
        print()
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")
        
        while True:
            try:
                choice = input(f"\n{prompt}").strip()
                choice_num = int(choice)
                
                if 1 <= choice_num <= len(options):
                    return choice_num - 1  # Return 0-based index
                else:
                    print(f"❌ Please enter a number between 1 and {len(options)}")
            except ValueError:
                print("❌ Please enter a valid number")
    
    def get_yes_no(self, prompt: str) -> bool:
        """Get yes/no confirmation from user.
        
        Args:
            prompt: Question to ask
            
        Returns:
            True for yes, False for no
        """
        while True:
            response = input(f"{prompt} (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            else:
                print("❌ Please enter 'y' for yes or 'n' for no")
    
    def press_enter_to_continue(self, message: str = "Press Enter to continue...") -> None:
        """Pause and wait for user to press enter.
        
        Args:
            message: Message to display
        """
        input(message)
