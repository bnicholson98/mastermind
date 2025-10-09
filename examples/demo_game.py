#!/usr/bin/env python
"""Demo script showing how to run a quick Mastermind game."""

from mastermind.config.settings import GameSettings
from mastermind.game.engine import GameEngine
from mastermind.players.human import HumanPlayer
from mastermind.ui.display import Display
from mastermind.ui.input import InputHandler
from mastermind.ui.colors import ColorSet


def main():
    """Run a simple 2-player, 1-round game for quick testing."""
    # Set up UI components
    color_set = ColorSet.default()
    display = Display(color_set, use_emoji=True, use_ansi=True)
    input_handler = InputHandler(color_set)
    
    # Show welcome
    display.show_welcome()
    
    # Get player names
    print("\nQuick Demo Game - 1 round only")
    print("Player 1 name: ", end="")
    name1 = input().strip() or "Player 1"
    print("Player 2 name: ", end="")
    name2 = input().strip() or "Player 2"
    
    # Create players
    player1 = HumanPlayer(name1, input_handler, display)
    player2 = HumanPlayer(name2, input_handler, display)
    
    # Create settings for a quick game
    settings = GameSettings(
        code_length=4,
        num_colors=6,
        max_attempts=10,
        num_rounds=1,  # Just 1 round for demo
        allow_duplicates=True
    )
    
    # Show settings
    display.show_game_settings(settings)
    input("\nPress Enter to start...")
    
    # Create and run the game
    engine = GameEngine(settings, player1, player2)
    
    # Play the single round
    display.clear_screen()
    display.show_round_header(
        1, 1, 
        engine.code_maker.get_name(),
        engine.code_breaker.get_name()
    )
    
    round_result = engine.play_round(1)
    
    # Show results
    display.show_round_result(round_result)
    display.show_final_scores(engine.scoreboard)
    
    print("\nThanks for playing the demo!")


if __name__ == "__main__":
    main()
