"""Game settings and data structures."""

from dataclasses import dataclass, field
from typing import List, Optional

from mastermind.config.constants import (
    DEFAULT_CODE_LENGTH,
    DEFAULT_NUM_COLORS,
    DEFAULT_MAX_ATTEMPTS,
    DEFAULT_NUM_ROUNDS,
    DEFAULT_ALLOW_DUPLICATES,
)


@dataclass
class GameSettings:
    """Configuration for a Mastermind game."""
    
    code_length: int = DEFAULT_CODE_LENGTH
    num_colors: int = DEFAULT_NUM_COLORS
    max_attempts: int = DEFAULT_MAX_ATTEMPTS
    num_rounds: int = DEFAULT_NUM_ROUNDS
    allow_duplicates: bool = DEFAULT_ALLOW_DUPLICATES


@dataclass
class GuessResult:
    """Result of a single guess."""
    
    guess: 'Code'  # Forward reference
    feedback: 'Feedback'  # Forward reference
    attempt_number: int


@dataclass
class RoundResult:
    """Result of a complete round."""
    
    round_number: int
    code_maker: str
    code_breaker: str
    secret_code: 'Code'
    guess_history: List[GuessResult]
    code_broken: bool
    attempts_used: int
    points_awarded: int


@dataclass
class GameResult:
    """Result of complete game."""
    
    rounds: List[RoundResult]
    winner: Optional[str]
    final_scores: dict  # player_name -> score
