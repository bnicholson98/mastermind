"""Feedback calculation for Mastermind guesses."""

from mastermind.game.code import Code


class Feedback:
    """Represents feedback for a guess."""
    
    def __init__(self, black_pegs: int, white_pegs: int):
        """Initialize feedback.
        
        Args:
            black_pegs: Number of correct color in correct position
            white_pegs: Number of correct color in wrong position
        """
        self.black_pegs = black_pegs
        self.white_pegs = white_pegs
    
    def is_correct(self, code_length: int) -> bool:
        """Check if the guess was completely correct.
        
        Args:
            code_length: Length of the code
            
        Returns:
            True if all pegs are correct
        """
        return self.black_pegs == code_length
    
    def __eq__(self, other: object) -> bool:
        """Check equality with another Feedback."""
        if not isinstance(other, Feedback):
            return False
        return self.black_pegs == other.black_pegs and self.white_pegs == other.white_pegs
    
    def __repr__(self) -> str:
        """Return string representation."""
        return f"Feedback(black={self.black_pegs}, white={self.white_pegs})"
    
    def __str__(self) -> str:
        """Return string for display."""
        # Note: ● = black (correct position), ○ = white (wrong position)
        return f"{'●' * self.black_pegs}{'○' * self.white_pegs}"


class FeedbackCalculator:
    """Calculate feedback for guesses."""
    
    @staticmethod
    def calculate(secret: Code, guess: Code) -> Feedback:
        """Calculate feedback for a guess against the secret code.
        
        Algorithm:
        1. First pass: Count exact matches (black pegs) and mark them
        2. Second pass: Count color matches in remaining positions (white pegs)
        3. Each peg in secret and guess can only be counted once
        
        Args:
            secret: The secret code
            guess: The player's guess
            
        Returns:
            Feedback object with black and white peg counts
            
        Example:
            >>> secret = Code(['R', 'G', 'B', 'Y'])
            >>> guess = Code(['R', 'B', 'G', 'Y'])
            >>> feedback = FeedbackCalculator.calculate(secret, guess)
            >>> print(feedback.black_pegs, feedback.white_pegs)  # 2 black, 2 white
        """
        black_pegs = 0
        white_pegs = 0
        
        # Track which positions have been matched
        secret_matched = [False] * len(secret)
        guess_matched = [False] * len(guess)
        
        # First pass: Count exact matches (black pegs)
        for i in range(len(secret)):
            if guess[i] == secret[i]:
                black_pegs += 1
                secret_matched[i] = True
                guess_matched[i] = True
        
        # Second pass: Count color matches in wrong positions (white pegs)
        for i in range(len(guess)):
            if guess_matched[i]:  # Already matched as black peg
                continue
            
            for j in range(len(secret)):
                if secret_matched[j]:  # Already matched
                    continue
                
                if guess[i] == secret[j]:
                    white_pegs += 1
                    secret_matched[j] = True
                    break  # Each guess peg can only match once
        
        return Feedback(black_pegs, white_pegs)
