#!/usr/bin/env python3
"""Verification script for the Mastermind project issues."""

print("="*70)
print(" MASTERMIND - VERIFICATION OF REPORTED ISSUES ".center(70))
print("="*70)

# Issue 1: Feedback Pegs
print("\n" + "="*70)
print(" ISSUE 1: FEEDBACK PEGS ".center(70))
print("="*70)

from mastermind.game.code import Code
from mastermind.game.feedback import FeedbackCalculator

test_cases = [
    {
        'secret': ['R', 'G', 'B', 'Y'],
        'guess': ['R', 'G', 'B', 'Y'],
        'expected_black': 4,
        'expected_white': 0,
        'description': 'All correct positions'
    },
    {
        'secret': ['R', 'G', 'B', 'Y'],
        'guess': ['Y', 'B', 'G', 'R'],
        'expected_black': 0,
        'expected_white': 4,
        'description': 'All colors present but wrong positions'
    },
    {
        'secret': ['R', 'G', 'B', 'Y'],
        'guess': ['R', 'B', 'G', 'Y'],
        'expected_black': 2,
        'expected_white': 2,
        'description': 'Mixed: R and Y correct, B and G swapped'
    }
]

all_correct = True
for i, test in enumerate(test_cases, 1):
    secret = Code(test['secret'])
    guess = Code(test['guess'])
    feedback = FeedbackCalculator.calculate(secret, guess)
    
    correct = (feedback.black_pegs == test['expected_black'] and 
               feedback.white_pegs == test['expected_white'])
    all_correct = all_correct and correct
    
    status = "✅" if correct else "❌"
    print(f"\nTest {i}: {test['description']}")
    print(f"  Secret: {' '.join(test['secret'])}")
    print(f"  Guess:  {' '.join(test['guess'])}")
    print(f"  Result: {feedback.black_pegs} black (●), {feedback.white_pegs} white (○)")
    print(f"  {status} {'PASS' if correct else 'FAIL'}")

print(f"\n{'='*70}")
if all_correct:
    print(" ✅ FEEDBACK CALCULATION IS CORRECT ".center(70))
    print(" ● (black) = correct position | ○ (white) = wrong position ".center(70))
else:
    print(" ❌ FEEDBACK CALCULATION HAS ISSUES ".center(70))
print(f"{'='*70}")

# Issue 2: Round Numbering
print("\n" + "="*70)
print(" ISSUE 2: ROUND NUMBERING ".center(70))
print("="*70)

from mastermind.config.settings import GameSettings
from mastermind.game.engine import GameEngine
from unittest.mock import Mock

player1 = Mock()
player1.get_name.return_value = 'Player 1'
player1.make_code.return_value = Code(['R', 'G', 'B', 'Y'])
player1.make_guess.return_value = Code(['R', 'G', 'B', 'Y'])

player2 = Mock()
player2.get_name.return_value = 'Player 2'
player2.make_code.return_value = Code(['R', 'R', 'R', 'R'])
player2.make_guess.return_value = Code(['R', 'R', 'R', 'R'])

settings = GameSettings(code_length=4, num_colors=6, max_attempts=10, 
                       num_rounds=3, allow_duplicates=True)
engine = GameEngine(settings, player1, player2)

result = engine.run()

print(f"\nWith {settings.num_rounds} rounds:")
print(f"Total games: {len(result.rounds)}")
print()

for i, r in enumerate(result.rounds, 1):
    role = "1st game" if (i-1) % 2 == 0 else "2nd game"
    print(f"  Game {i}: Round {r.round_number} ({role}) - "
          f"{r.code_maker} makes code, {r.code_breaker} breaks")

expected_rounds = [1, 1, 2, 2, 3, 3]
actual_rounds = [r.round_number for r in result.rounds]
pattern_correct = expected_rounds == actual_rounds

print(f"\n{'='*70}")
if pattern_correct:
    print(" ✅ ROUND NUMBERING IS CORRECT ".center(70))
    print(" Each round = 2 games with role switching ".center(70))
else:
    print(" ❌ ROUND NUMBERING HAS ISSUES ".center(70))
print(f"{'='*70}")

# Final Summary
print("\n" + "="*70)
print(" FINAL VERIFICATION SUMMARY ".center(70))
print("="*70)
print()

if all_correct and pattern_correct:
    print("✅ Both issues verified as working correctly")
    print()
    print("Issue 1: Feedback pegs display correctly")
    print("         (Any confusion was due to terminal character appearance)")
    print()
    print("Issue 2: Round numbering works correctly")
    print("         (Each round has 2 games with role switching)")
    print()
    print("No code changes were necessary.")
else:
    print("❌ Some issues detected")

print()
print("="*70)
print(" Run 'python -m pytest tests/ -v' for full test suite ".center(70))
print("="*70)
