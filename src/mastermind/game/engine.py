"""Game engine for orchestrating Mastermind gameplay."""

from typing import List

from mastermind.config.settings import GameSettings, GameResult, RoundResult, GuessResult
from mastermind.players.base import Player
from mastermind.game.feedback import FeedbackCalculator
from mastermind.game.score import ScoreBoard


class GameEngine:
    """Orchestrates the Mastermind game flow."""
    
    def __init__(self, settings: GameSettings, player1: Player, player2: Player):
        """Initialize the game engine.
        
        Args:
            settings: Game configuration
            player1: First player
            player2: Second player
        """
        self.settings = settings
        self.player1 = player1
        self.player2 = player2
        self.scoreboard = ScoreBoard()
        
        # Track current roles
        self.code_maker = player1
        self.code_breaker = player2
    
    def run(self) -> GameResult:
        """Run the complete game.
        
        Returns:
            GameResult with all round results and final scores
        """
        rounds: List[RoundResult] = []
        
        # Each round consists of TWO games (each player gets to be code maker once)
        for round_num in range(1, self.settings.num_rounds + 1):
            # First game of the round
            round_result = self.play_round(round_num)
            rounds.append(round_result)
            
            # Switch roles
            self.switch_players()
            
            # Second game of the round (same round number, but players switched)
            round_result = self.play_round(round_num)
            rounds.append(round_result)
            
            # Switch back for next round (so player1 starts as maker again)
            if round_num < self.settings.num_rounds:
                self.switch_players()
        
        winner = self.scoreboard.get_winner()
        final_scores = self.scoreboard.get_all_scores()
        
        return GameResult(rounds=rounds, winner=winner, final_scores=final_scores)
    
    def play_round(self, round_num: int) -> RoundResult:
        """Play a single round.
        
        Args:
            round_num: Current round number
            
        Returns:
            RoundResult with complete round information
        """
        # Code maker creates the secret code
        secret_code = self.code_maker.make_code(self.settings)
        
        # Code breaker tries to guess
        guess_history: List[GuessResult] = []
        code_broken = False
        
        for attempt in range(1, self.settings.max_attempts + 1):
            # Get guess from code breaker
            guess = self.code_breaker.make_guess(attempt, guess_history, self.settings)
            
            # Calculate feedback
            feedback = FeedbackCalculator.calculate(secret_code, guess)
            
            # Record the guess
            guess_result = GuessResult(
                guess=guess,
                feedback=feedback,
                attempt_number=attempt
            )
            guess_history.append(guess_result)
            
            # Check if code was broken
            if feedback.is_correct(self.settings.code_length):
                code_broken = True
                break
        
        # Calculate and record score
        attempts_used = len(guess_history)
        points = self.scoreboard.add_round_score(
            self.code_maker.get_name(),
            attempts_used,
            self.settings.max_attempts,
            code_broken
        )
        
        return RoundResult(
            round_number=round_num,
            code_maker=self.code_maker.get_name(),
            code_breaker=self.code_breaker.get_name(),
            secret_code=secret_code,
            guess_history=guess_history,
            code_broken=code_broken,
            attempts_used=attempts_used,
            points_awarded=points
        )
    
    def switch_players(self) -> None:
        """Switch roles between code maker and code breaker."""
        self.code_maker, self.code_breaker = self.code_breaker, self.code_maker
