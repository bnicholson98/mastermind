"""Command-line interface for Mastermind game."""

import argparse
from typing import Optional, Tuple

from mastermind.config.settings import GameSettings
from mastermind.config.constants import DEFAULT_COLORS
from mastermind.game.engine import GameEngine
from mastermind.players.base import Player
from mastermind.players.human import HumanPlayer
from mastermind.players.bot import BotPlayer
from mastermind.strategies.random_strategy import RandomStrategy
from mastermind.strategies.simple_strategy import SimpleStrategy
from mastermind.strategies.knuth_strategy import KnuthStrategy
from mastermind.ui.display import Display
from mastermind.ui.input import InputHandler
from mastermind.ui.messages import GAME_MODES, WELCOME_MESSAGE, PLAY_AGAIN_PROMPT
from mastermind.ui.colors import ColorSet


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Mastermind - A classic code-breaking puzzle game"
    )
    
    parser.add_argument(
        "--pegs",
        type=int,
        default=4,
        help="Number of pegs in the code (default: 4)"
    )
    
    parser.add_argument(
        "--colors",
        type=int,
        default=6,
        help="Number of colors available (default: 6)"
    )
    
    parser.add_argument(
        "--tries",
        type=int,
        default=10,
        help="Maximum number of attempts (default: 10)"
    )
    
    parser.add_argument(
        "--rounds",
        type=int,
        default=5,
        help="Number of rounds to play (default: 5)"
    )
    
    parser.add_argument(
        "--no-duplicates",
        action="store_true",
        help="Disallow duplicate colors in codes"
    )
    
    parser.add_argument(
        "--no-emoji",
        action="store_true",
        help="Disable emoji display"
    )
    
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI color codes"
    )
    
    return parser.parse_args()


def get_player_names(input_handler: InputHandler, mode: int) -> Tuple[str, str]:
    """Get player names based on game mode.
    
    Args:
        input_handler: Input handler for user input
        mode: Game mode (0=HvH, 1=HvB)
        
    Returns:
        Tuple of (player1_name, player2_name)
    """
    if mode == 0:  # Human vs Human
        print("\nPlayer 1:")
        while True:
            name1 = input("Enter your name: ").strip()
            if name1:
                break
            print("❌ Name cannot be blank. Please enter a name.")
        print(f"Welcome, {name1}!")
        
        print("\nPlayer 2:")
        while True:
            name2 = input("Enter your name: ").strip()
            if name2:
                break
            print("❌ Name cannot be blank. Please enter a name.")
        print(f"Welcome, {name2}!")
        
        return name1, name2
    
    else:  # mode == 1, Human vs Bot
        print("\nEnter your name:")
        while True:
            name = input("Name: ").strip()
            if name:
                break
            print("❌ Name cannot be blank. Please enter a name.")
        return name, "Computer"


def get_bot_difficulty(input_handler: InputHandler) -> str:
    """Get bot difficulty level from user.
    
    Args:
        input_handler: Input handler for user input
        
    Returns:
        Difficulty level ('easy', 'medium', or 'hard')
    """
    difficulties = ["Easy (Random)", "Medium (Smart)", "Hard (Expert)", "Back"]
    choice = input_handler.get_menu_choice(difficulties, "Select bot difficulty: ")
    
    if choice == 3:  # Back
        return None
    
    return ['easy', 'medium', 'hard'][choice]


def create_bot_player(name: str, difficulty: str, settings: GameSettings) -> BotPlayer:
    """Create a bot player with specified difficulty.
    
    Args:
        name: Bot name
        difficulty: Difficulty level ('easy', 'medium', or 'hard')
        settings: Game settings for strategy initialization
        
    Returns:
        BotPlayer with appropriate strategy
    """
    if difficulty == 'easy':
        strategy = RandomStrategy(settings)
    elif difficulty == 'medium':
        strategy = SimpleStrategy(settings)
    else:  # hard
        strategy = KnuthStrategy(settings)
    
    return BotPlayer(name, strategy)


def create_players(mode: int, names: Tuple[str, str], 
                   input_handler: InputHandler, display: Display,
                   settings: GameSettings) -> Tuple[Player, Player]:
    """Create players based on game mode.
    
    Args:
        mode: Game mode
        names: Player names
        input_handler: Input handler
        display: Display manager
        settings: Game settings (needed for bot strategy)
        
    Returns:
        Tuple of (player1, player2)
    """
    if mode == 0:  # Human vs Human
        player1 = HumanPlayer(names[0], input_handler, display)
        player2 = HumanPlayer(names[1], input_handler, display)
    else:  # mode == 1: Human vs Bot
        difficulty = get_bot_difficulty(input_handler)
        if difficulty is None:
            return None  # User went back
        player1 = HumanPlayer(names[0], input_handler, display)
        player2 = create_bot_player(names[1], difficulty, settings)
    
    return player1, player2


def play_round_with_display(engine: GameEngine, round_num: int, display: Display) -> 'RoundResult':
    """Play a round with live display for bot guesses.
    
    Args:
        engine: Game engine
        round_num: Current round number
        display: Display manager
        
    Returns:
        RoundResult
    """
    from mastermind.config.settings import GuessResult
    from mastermind.game.feedback import FeedbackCalculator
    
    # Code maker creates the secret code
    secret_code = engine.code_maker.make_code(engine.settings)
    
    # Code breaker tries to guess
    guess_history = []
    code_broken = False
    
    # Check if breaker is a bot
    is_bot = isinstance(engine.code_breaker, BotPlayer)
    
    # Show header for bot attempts
    if is_bot:
        print(f"\n{engine.code_breaker.get_name()} is thinking...")
        print("-" * 50)
    
    for attempt in range(1, engine.settings.max_attempts + 1):
        # Get guess from code breaker
        guess = engine.code_breaker.make_guess(attempt, guess_history, engine.settings)
        
        # Calculate feedback
        feedback = FeedbackCalculator.calculate(secret_code, guess)
        
        # If bot is guessing, show the attempt immediately
        if is_bot:
            display.show_guess_result(attempt, guess, feedback)
            import time
            time.sleep(0.5)  # Brief pause so player can see the guess
        
        # Record the guess
        guess_result = GuessResult(
            guess=guess,
            feedback=feedback,
            attempt_number=attempt
        )
        guess_history.append(guess_result)
        
        # Check if code was broken
        if feedback.is_correct(engine.settings.code_length):
            code_broken = True
            break
    
    # Calculate and record score
    attempts_used = len(guess_history)
    points = engine.scoreboard.add_round_score(
        engine.code_maker.get_name(),
        attempts_used,
        engine.settings.max_attempts,
        code_broken
    )
    
    from mastermind.config.settings import RoundResult
    return RoundResult(
        round_number=round_num,
        code_maker=engine.code_maker.get_name(),
        code_breaker=engine.code_breaker.get_name(),
        secret_code=secret_code,
        guess_history=guess_history,
        code_broken=code_broken,
        attempts_used=attempts_used,
        points_awarded=points
    )


def play_game(settings: GameSettings, player1: Player, player2: Player, display: Display) -> None:
    """Play a complete game.
    
    Args:
        settings: Game settings
        player1: First player
        player2: Second player  
        display: Display manager
    """
    engine = GameEngine(settings, player1, player2)
    
    # Show game settings
    display.show_game_settings(settings)
    input("\nPress Enter to start the game...")
    
    # Play the game - each round has two games (each player as maker once)
    game_count = 0
    for round_num in range(1, settings.num_rounds + 1):
        # First game of the round
        game_count += 1
        display.clear_screen()
        display.show_round_header(
            round_num, 
            settings.num_rounds,
            engine.code_maker.get_name(),
            engine.code_breaker.get_name()
        )
        
        # Play first half of round
        round_result = play_round_with_display(engine, round_num, display)
        display.show_round_result(round_result)
        
        # Switch players
        engine.switch_players()
        input("\nPress Enter to switch roles...")
        
        # Second game of the round
        game_count += 1
        display.clear_screen()
        display.show_round_header(
            round_num, 
            settings.num_rounds,
            engine.code_maker.get_name(),
            engine.code_breaker.get_name()
        )
        
        # Play second half of round
        round_result = play_round_with_display(engine, round_num, display)
        display.show_round_result(round_result)
        
        # Switch back for next round (if not last round)
        if round_num < settings.num_rounds:
            engine.switch_players()
            input("\nPress Enter to continue to next round...")
    
    # Show final results
    display.clear_screen()
    display.show_final_scores(engine.scoreboard)


def main():
    """Main entry point for the game."""
    args = parse_args()
    
    # Create display and input handler
    color_set = ColorSet.default()
    display = Display(
        color_set=color_set,
        use_emoji=not args.no_emoji,
        use_ansi=not args.no_color
    )
    input_handler = InputHandler(color_set)
    
    # Show welcome
    display.clear_screen()
    display.show_welcome()
    print(WELCOME_MESSAGE)
    
    playing = True
    while playing:
        # Get game mode
        mode_choice = input_handler.get_menu_choice(GAME_MODES, "Select game mode: ")
        
        if mode_choice == 2:  # Quit
            print("\nThanks for playing! Goodbye! 👋")
            break
        
        # Create game settings first (needed for bot players)
        settings = GameSettings(
            code_length=args.pegs,
            num_colors=args.colors,
            max_attempts=args.tries,
            num_rounds=args.rounds,
            allow_duplicates=not args.no_duplicates
        )
        
        # Validate settings
        if not settings.allow_duplicates and settings.code_length > settings.num_colors:
            print(f"\n❌ Error: Cannot have {settings.code_length} pegs without duplicates")
            print(f"   when only {settings.num_colors} colors are available.")
            print("   Either reduce pegs, increase colors, or allow duplicates.")
            continue
        
        # Get player names
        names = get_player_names(input_handler, mode_choice)
        
        # Create players (now includes settings for bot strategy)
        players = create_players(mode_choice, names, input_handler, display, settings)
        
        # Check if user went back from bot difficulty selection
        if players is None:
            continue
        
        player1, player2 = players
        
        # Play the game
        display.clear_screen()
        play_game(settings, player1, player2, display)
        
        # Ask to play again
        playing = input_handler.get_yes_no(PLAY_AGAIN_PROMPT)
        if playing:
            display.clear_screen()
            display.show_welcome()


if __name__ == "__main__":
    main()
