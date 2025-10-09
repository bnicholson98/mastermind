"""Text messages and templates for the game."""

# Game modes
GAME_MODES = [
    "Human vs Human",
    "Human vs Bot (You break the code)",
    "Human vs Bot (You make the code)",
    "Quit"
]

# Messages
WELCOME_MESSAGE = """
Welcome to Mastermind!

In this game, one player creates a secret code and the other tries to break it.
After each guess, you'll receive feedback:
  ● = Correct color in correct position
  ○ = Correct color in wrong position

Good luck!
"""

CODE_MAKER_PROMPT = "Create your secret code"
CODE_BREAKER_PROMPT = "Make your guess"

ROUND_COMPLETE_MESSAGE = "Round complete! "
GAME_COMPLETE_MESSAGE = "Game Over!"

PLAY_AGAIN_PROMPT = "Would you like to play again?"
