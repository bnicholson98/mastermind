"""Scoring system for Mastermind game."""

from typing import Dict, Optional

from mastermind.config.constants import POINTS_FOR_UNBROKEN_CODE


class ScoreBoard:
    """Track scores across rounds."""
    
    def __init__(self):
        """Initialize an empty scoreboard."""
        self._scores: Dict[str, int] = {}
    
    def add_round_score(self, player: str, attempts_used: int, max_attempts: int, 
                       code_broken: bool) -> int:
        """Add score for a round.
        
        Scoring:
        - Code not broken: (max_attempts + 1) points to code maker
        - Code broken: attempts_used points to code maker
        
        Args:
            player: Name of the code maker (who receives points)
            attempts_used: Number of attempts the code breaker used
            max_attempts: Maximum attempts allowed
            code_broken: Whether the code was broken
            
        Returns:
            Points awarded this round
        """
        if not code_broken:
            points = max_attempts + 1  # 11 points for 10 max attempts
        else:
            points = attempts_used  # 1 point per attempt taken
        
        if player not in self._scores:
            self._scores[player] = 0
        self._scores[player] += points
        
        return points
    
    def get_score(self, player: str) -> int:
        """Get current score for a player.
        
        Args:
            player: Player name
            
        Returns:
            Current score (0 if player not found)
        """
        return self._scores.get(player, 0)
    
    def get_winner(self) -> Optional[str]:
        """Get the player with the highest score.
        
        Returns:
            Name of winning player, or None if tie or no scores
        """
        if not self._scores:
            return None
        
        max_score = max(self._scores.values())
        winners = [player for player, score in self._scores.items() if score == max_score]
        
        # Return None if tie
        if len(winners) > 1:
            return None
        
        return winners[0]
    
    def get_all_scores(self) -> Dict[str, int]:
        """Get all scores.
        
        Returns:
            Dictionary of player name to score
        """
        return self._scores.copy()
