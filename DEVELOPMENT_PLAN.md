# Development Plan

## Overview

Mastermind terminal game with Human vs Human and Human vs Bot modes. Pure Python, clean architecture, intelligent AI.

**Goals:**
- Playable terminal game with color feedback
- Human and Bot players (both can be maker or breaker)
- Simple AI using constraint satisfaction
- Clean, testable code

---

## Architecture

```
src/mastermind/
├── game/         # Core logic (Code, Feedback, Engine, Score)
├── players/      # Human & Bot players
├── strategies/   # AI algorithms
├── ui/          # Display, Colors, Input
└── config/      # Settings, Constants
```

**Design Principles:**
- Separation of concerns
- Dependency injection
- Testability first
- Type hints everywhere

---

## Implementation Phases

### ✅ Phase 1: Foundation
- [x] Project structure
- [x] Package configuration

### ✅ Phase 2: Core Game Logic
- [x] Implement `Code` class
- [x] Implement `FeedbackCalculator` (CRITICAL - needs extensive tests!)
- [x] Implement `ScoreBoard`
- [x] Implement `GameEngine`
- [x] Unit tests for all above
- [x] Integration tests for full game flow

**Critical:** Feedback algorithm handles duplicates correctly! ✅

### ✅ Phase 3: UI Components
- [x] Implement `ColorSet` with emoji/ANSI
- [x] Implement `Display` for terminal output
- [x] Implement `InputHandler` with validation
- [x] Implement `messages` for text constants
- [x] Unit tests for all UI components

### ✅ Phase 4: Human Player
- [x] Implement `Player` ABC (already done in Phase 2)
- [x] Implement `HumanPlayer`
- [x] Implement CLI for game execution
- [x] Test Human vs Human mode
- [x] Make game fully playable

### ✅ Phase 5: AI Player
- [x] Implement `GuessingStrategy` ABC
- [x] Implement `RandomStrategy` (Easy - random guessing)
- [x] Implement `SimpleStrategy` (Medium - constraint satisfaction)
- [x] Implement `KnuthStrategy` (Hard - minimax algorithm)
- [x] Implement `BotPlayer`
- [x] Integrate bot difficulty selection in CLI
- [x] Test all strategies and bot player

### Phase 6: CLI & Integration
- [ ] Implement CLI with argparse
- [ ] Game mode selection
- [ ] Integration tests
- [ ] Polish & bug fixes

---

## Development Checklist

### Code Quality
- [ ] Type hints on all public functions
- [ ] Docstrings for all classes/methods
- [ ] Format with `black`
- [ ] Lint with `flake8`
- [ ] Type check with `mypy`

### Testing
- [ ] Unit tests for game logic (>90% coverage)
- [ ] Test feedback algorithm edge cases
- [ ] Integration tests for full game flow
- [ ] Manual testing on different terminals

### Documentation
- [ ] Keep README updated
- [ ] Document AI algorithm
- [ ] Add usage examples

---

## Key Implementation Notes

### Feedback Algorithm (CRITICAL!)
```python
def calculate(secret: Code, guess: Code) -> Feedback:
    # 1. Count exact matches (black pegs)
    # 2. Mark matched positions
    # 3. Count color matches from remaining (white pegs)
    # Each peg can only be counted ONCE!
```

**Test cases needed:**
- All correct
- All wrong  
- Mixed feedback
- Duplicates in secret
- Duplicates in guess
- Duplicates in both

### AI Strategy (SimpleAI)
```python
# 1. Generate all possible codes (~1296 for standard game)
# 2. Make initial guess (use diverse colors)
# 3. Filter possibilities based on feedback
# 4. Repeat until solved
```

**Target:** <6 attempts average, >99% success rate

### Default Configuration
- Code length: 4
- Colors: 6 (R, G, B, Y, P, O)
- Max attempts: 10
- Rounds: 5
- Duplicates: Allowed

---

## Success Criteria

- [ ] Game runs without errors
- [ ] All game modes work (HvH, HvB both ways)
- [ ] AI solves consistently
- [ ] Test coverage >85%
- [ ] Clean, readable code
- [ ] Good user experience

---

## Timeline

| Phase | Est. Time |
|-------|-----------|
| Phase 2 | 2 days |
| Phase 3 | 2 days |
| Phase 4 | 1 day |
| Phase 5 | 3 days |
| Phase 6 | 2 days |
| **Total** | **~10 days** |

---

## Quick Reference

**Installation:**
```bash
# Install package (editable mode)
pip install -e .

# Install with dev dependencies
pip install -e ".[dev]"
```

**Run tests:**
```bash
pytest
pytest --cov=mastermind
```

**Code quality:**
```bash
black src/ tests/
flake8 src/ tests/
mypy src/
```

**Run game:**
```bash
python -m mastermind
# or after installation:
mastermind
```
