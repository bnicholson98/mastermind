"""Display manager for terminal output."""

import os
from typing import List

from mastermind.config.settings import GameSettings, RoundResult, GuessResult
from mastermind.game.code import Code
from mastermind.game.feedback import Feedback
from mastermind.game.score import ScoreBoard
from mastermind.ui.colors import ColorSet


class Display:
    """Manages terminal display output."""
    
    def __init__(self, color_set: ColorSet = None, use_emoji: bool = True, use_ansi: bool = True):
        """Initialize display manager.
        
        Args:
            color_set: Colors to use (defaults to standard set)
            use_emoji: Whether to use emoji
            use_ansi: Whether to use ANSI color codes
        """
        self.color_set = color_set or ColorSet.default()
        self.use_emoji = use_emoji
        self.use_ansi = use_ansi
    
    def clear_screen(self) -> None:
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_welcome(self) -> None:
        """Display welcome message."""
        print("\n" + "=" * 50)
        print("🎮  MASTERMIND  🎮".center(50))
        print("=" * 50)
        print("\nWelcome to Mastermind!")
        print("Can you crack the code?")
    
    def show_game_settings(self, settings: GameSettings) -> None:
        """Display current game settings.
        
        Args:
            settings: Current game configuration
        """
        print("\n--- Game Settings ---")
        print(f"Code Length: {settings.code_length} pegs")
        print(f"Available Colors: {settings.num_colors}")
        print(f"Max Attempts: {settings.max_attempts}")
        print(f"Number of Rounds: {settings.num_rounds}")
        print(f"Duplicates: {'Allowed' if settings.allow_duplicates else 'Not Allowed'}")
    
    def show_round_header(self, round_num: int, total: int, maker: str, breaker: str) -> None:
        """Display round header.
        
        Args:
            round_num: Current round number
            total: Total rounds
            maker: Name of code maker
            breaker: Name of code breaker
        """
        print("\n" + "=" * 50)
        print(f"ROUND {round_num} / {total}".center(50))
        print("=" * 50)
        print(f"Code Maker: {maker}")
        print(f"Code Breaker: {breaker}")
        print("-" * 50)
    
    def show_guess_result(self, attempt: int, guess: Code, feedback: Feedback) -> None:
        """Display a single guess and its feedback.
        
        Args:
            attempt: Attempt number
            guess: The guess code
            feedback: Feedback for the guess
        """
        # Render the guess
        guess_display = " ".join([
            self.color_set.render(peg, self.use_emoji, self.use_ansi) 
            for peg in guess.pegs
        ])
        
        # Render feedback
        feedback_str = str(feedback)
        
        print(f"Attempt {attempt:2d}: {guess_display}  |  {feedback_str}")
    
    def show_history(self, history: List[GuessResult]) -> None:
        """Display complete guess history.
        
        Args:
            history: List of all guesses and feedback
        """
        if not history:
            print("No guesses yet.")
            return
        
        print("\nGuess History:")
        print("-" * 50)
        for result in history:
            self.show_guess_result(result.attempt_number, result.guess, result.feedback)
    
    def show_round_result(self, result: RoundResult) -> None:
        """Display round outcome.
        
        Args:
            result: Complete round result
        """
        print("\n" + "=" * 50)
        if result.code_broken:
            print(f"🎉 CODE BROKEN in {result.attempts_used} attempts! 🎉".center(50))
        else:
            print(f"❌ CODE NOT BROKEN ❌".center(50))
        
        # Show the secret code
        secret_display = " ".join([
            self.color_set.render(peg, self.use_emoji, self.use_ansi)
            for peg in result.secret_code.pegs
        ])
        print(f"\nSecret Code was: {secret_display}")
        
        print(f"\nPoints awarded to {result.code_maker}: {result.points_awarded}")
        print("=" * 50)
    
    def show_final_scores(self, scoreboard: ScoreBoard) -> None:
        """Display final game scores.
        
        Args:
            scoreboard: Final scoreboard
        """
        print("\n" + "=" * 50)
        print("FINAL SCORES".center(50))
        print("=" * 50)
        
        scores = scoreboard.get_all_scores()
        if not scores:
            print("No scores recorded.")
            return
        
        # Sort by score descending
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        for i, (player, score) in enumerate(sorted_scores, 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "  "
            print(f"{medal} {player}: {score} points")
        
        winner = scoreboard.get_winner()
        if winner:
            print(f"\n🏆 WINNER: {winner} 🏆")
        else:
            print("\n🤝 It's a TIE! 🤝")
    
    def show_colors(self) -> None:
        """Display available colors."""
        print("\nAvailable Colors:")
        for color in self.color_set.colors:
            rendered = color.render(self.use_emoji, self.use_ansi)
            print(f"  {color.symbol} = {rendered} ({color.name})")
