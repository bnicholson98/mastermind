#!/usr/bin/env python3
"""Demo script showing bot player capabilities."""

from mastermind.config.settings import GameSettings
from mastermind.game.code import Code
from mastermind.game.feedback import FeedbackCalculator
from mastermind.config.settings import GuessResult
from mastermind.players.bot import BotPlayer
from mastermind.strategies.random_strategy import RandomStrategy
from mastermind.strategies.simple_strategy import SimpleStrategy
from mastermind.strategies.knuth_strategy import KnuthStrategy

print("="*70)
print(" MASTERMIND BOT DEMONSTRATION ".center(70))
print("="*70)

# Game settings
settings = GameSettings(
    code_length=4,
    num_colors=6,
    max_attempts=10,
    num_rounds=1,
    allow_duplicates=True
)

# Secret code to crack
secret = Code(['R', 'G', 'B', 'Y'])
print(f"\n🎯 Secret Code: {' '.join(secret.pegs)}")
print(f"   (The bots don't know this!)")

# Test each difficulty level
strategies = [
    ("Easy", RandomStrategy(settings)),
    ("Medium", SimpleStrategy(settings)),
    ("Hard", KnuthStrategy(settings))
]

print("\n" + "="*70)

for difficulty, strategy in strategies:
    print(f"\n{difficulty} Difficulty ({strategy.get_name()} Strategy)")
    print("-"*70)
    
    bot = BotPlayer(f"{difficulty}Bot", strategy)
    strategy.reset()
    history = []
    
    for attempt in range(1, settings.max_attempts + 1):
        guess = bot.make_guess(attempt, history, settings)
        feedback = FeedbackCalculator.calculate(secret, guess)
        history.append(GuessResult(guess, feedback, attempt))
        
        # Display attempt
        guess_str = ' '.join(guess.pegs)
        feedback_str = f"{'●' * feedback.black_pegs}{'○' * feedback.white_pegs}"
        print(f"  Attempt {attempt}: {guess_str}  →  {feedback_str}")
        
        if feedback.is_correct(settings.code_length):
            print(f"  ✅ SOLVED in {attempt} attempts!")
            break
    else:
        print(f"  ❌ Failed to solve within {settings.max_attempts} attempts")

print("\n" + "="*70)
print(" SUMMARY ".center(70))
print("="*70)
print()
print("Easy (Random):   Makes random guesses, doesn't learn")
print("Medium (Simple): Uses constraint satisfaction, eliminates")
print("                 impossible codes based on feedback")
print("Hard (Knuth):    Uses minimax algorithm for optimal play,")
print("                 guarantees solution in ≤5 attempts")
print()
print("="*70)
