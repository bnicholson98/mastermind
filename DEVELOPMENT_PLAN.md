# Mastermind Development Plan

This document outlines the technical architecture, implementation phases, and development guidelines for the Mastermind terminal game.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Technical Stack](#technical-stack)
3. [Architecture](#architecture)
4. [Module Specifications](#module-specifications)
5. [Development Phases](#development-phases)
6. [Testing Strategy](#testing-strategy)
7. [Code Standards](#code-standards)
8. [Future Enhancements](#future-enhancements)

---

## Project Overview

### Goals
- Create a fully functional Mastermind game playable in the terminal
- Support both Human vs Human and Human vs Bot modes
- Implement an intelligent AI solver using logical deduction
- Maintain clean, modular, testable code
- Provide excellent user experience with clear feedback and visual appeal

### Non-Goals
- GUI implementation (terminal only)
- Network multiplayer
- Database persistence
- Web interface

---

## Technical Stack

### Core
- **Python**: 3.8+
- **Standard Library Only**: No external runtime dependencies

### Development Tools
- **pytest**: Testing framework
- **pytest-cov**: Code coverage
- **black**: Code formatting
- **flake8**: Linting
- **mypy**: Type checking

### Package Management
- **setuptools**: For package installation
- **pyproject.toml**: Modern Python packaging

---

## Architecture

### Design Principles
1. **Separation of Concerns**: Game logic, UI, and AI are distinct modules
2. **Single Responsibility**: Each class/function has one clear purpose
3. **Dependency Injection**: Game components receive dependencies explicitly
4. **Testability**: All game logic can be tested without UI interaction
5. **Extensibility**: Easy to add new color sets, difficulty levels, or AI strategies

### Module Structure

```
mastermind/
├── src/mastermind/
│   ├── __init__.py           # Package initialization
│   ├── __main__.py           # Entry point for python -m mastermind
│   ├── cli.py                # Command-line interface and argument parsing
│   ├── game/
│   │   ├── __init__.py
│   │   ├── engine.py         # Core game engine and round management
│   │   ├── code.py           # Code generation and validation
│   │   ├── feedback.py       # Feedback calculation logic
│   │   └── score.py          # Scoring system
│   ├── players/
│   │   ├── __init__.py
│   │   ├── base.py           # Abstract player interface
│   │   ├── human.py          # Human player implementation
│   │   └── bot.py            # AI player implementation
│   ├── strategies/
│   │   ├── __init__.py
│   │   ├── base.py           # Abstract strategy interface
│   │   ├── random_guess.py   # Simple random guessing
│   │   ├── simple_ai.py      # Basic logical deduction
│   │   └── knuth.py          # Advanced Knuth's algorithm (optional)
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── display.py        # Terminal output formatting
│   │   ├── colors.py         # Color definitions and rendering
│   │   ├── input.py          # User input handling and validation
│   │   └── messages.py       # Text constants and templates
│   └── config/
│       ├── __init__.py
│       ├── settings.py       # Configuration dataclasses
│       └── constants.py      # Game constants
├── tests/
│   ├── __init__.py
│   ├── conftest.py           # Pytest fixtures
│   ├── test_game/
│   │   ├── test_engine.py
│   │   ├── test_code.py
│   │   ├── test_feedback.py
│   │   └── test_score.py
│   ├── test_players/
│   │   ├── test_human.py
│   │   └── test_bot.py
│   ├── test_strategies/
│   │   └── test_simple_ai.py
│   └── test_ui/
│       ├── test_colors.py
│       └── test_input.py
├── examples/
│   ├── basic_game.py         # Simple usage example
│   └── custom_config.py      # Configuration examples
├── docs/
│   ├── game_rules.md         # Detailed rules
│   ├── ai_strategy.md        # AI algorithm explanation
│   └── api_reference.md      # Code documentation
├── .gitignore
├── pyproject.toml
├── setup.py
├── requirements.txt          # Empty (no runtime deps)
├── requirements-dev.txt      # Development dependencies
├── README.md
├── DEVELOPMENT_PLAN.md
└── LICENSE
```

---

## Module Specifications

### 1. `cli.py` - Command Line Interface

**Purpose**: Parse command-line arguments and launch the game

**Key Components**:
- `parse_args()`: Parse CLI arguments using argparse
- `main()`: Application entry point
- Argument validation
- Help text generation

**Arguments**:
- `--pegs`: Number of pegs (default: 4)
- `--colors`: Number of colors (default: 6)
- `--tries`: Max attempts (default: 10)
- `--rounds`: Number of rounds (default: 5)
- `--no-duplicates`: Disable duplicate colors
- `--mode`: Game mode (interactive/bot)
- `--debug`: Enable debug mode

---

### 2. `game/engine.py` - Game Engine

**Purpose**: Orchestrate game flow, manage rounds, and track state

**Key Classes**:

#### `GameEngine`
```python
class GameEngine:
    def __init__(self, settings: GameSettings, code_maker: Player, code_breaker: Player)
    def run(self) -> GameResult
    def play_round(self, round_num: int) -> RoundResult
    def switch_players(self) -> None
```

**Responsibilities**:
- Round management
- Turn coordination
- Score tracking
- Win/loss detection
- Game state management

---

### 3. `game/code.py` - Code Management

**Purpose**: Generate, validate, and store secret codes

**Key Classes**:

#### `Code`
```python
class Code:
    def __init__(self, pegs: List[str])
    def validate(self, available_colors: List[str], allow_duplicates: bool) -> bool
    def to_string(self) -> str
    def __eq__(self, other: Code) -> bool
```

#### `CodeGenerator`
```python
class CodeGenerator:
    def generate_random(self, length: int, colors: List[str], allow_duplicates: bool) -> Code
    def from_string(self, code_str: str) -> Code
```

---

### 4. `game/feedback.py` - Feedback Calculator

**Purpose**: Calculate black and white pegs based on guess vs. secret code

**Key Classes**:

#### `Feedback`
```python
class Feedback:
    def __init__(self, black_pegs: int, white_pegs: int)
    def is_correct(self, code_length: int) -> bool
    def __str__(self) -> str
```

#### `FeedbackCalculator`
```python
class FeedbackCalculator:
    @staticmethod
    def calculate(secret: Code, guess: Code) -> Feedback
```

**Algorithm**:
1. First pass: Count exact matches (black pegs)
2. Second pass: Count color matches in wrong positions (white pegs)
3. Handle duplicates correctly (each peg can only be counted once)

---

### 5. `game/score.py` - Scoring System

**Purpose**: Calculate and track player scores

**Key Classes**:

#### `ScoreBoard`
```python
class ScoreBoard:
    def add_round_score(self, player: str, attempts_used: int, max_attempts: int) -> None
    def get_score(self, player: str) -> int
    def get_winner(self) -> Optional[str]
    def get_summary(self) -> Dict[str, int]
```

**Scoring Formula**:
```python
# If code not broken: 10 points
# If broken: (max_attempts - attempts_used) points
```

---

### 6. `players/base.py` - Player Interface

**Purpose**: Define abstract interface for all player types

**Key Classes**:

#### `Player` (Abstract Base Class)
```python
class Player(ABC):
    def __init__(self, name: str)
    
    @abstractmethod
    def make_code(self, settings: GameSettings) -> Code
    
    @abstractmethod
    def make_guess(self, attempt: int, history: List[GuessResult]) -> Code
    
    def get_name(self) -> str
```

---

### 7. `players/human.py` - Human Player

**Purpose**: Handle human player interactions

**Key Classes**:

#### `HumanPlayer`
```python
class HumanPlayer(Player):
    def __init__(self, name: str, input_handler: InputHandler)
    def make_code(self, settings: GameSettings) -> Code
    def make_guess(self, attempt: int, history: List[GuessResult]) -> Code
```

---

### 8. `players/bot.py` - AI Player

**Purpose**: Implement computer player with strategy

**Key Classes**:

#### `BotPlayer`
```python
class BotPlayer(Player):
    def __init__(self, name: str, strategy: GuessingStrategy)
    def make_code(self, settings: GameSettings) -> Code
    def make_guess(self, attempt: int, history: List[GuessResult]) -> Code
```

---

### 9. `strategies/base.py` - Strategy Interface

**Purpose**: Define interface for AI guessing strategies

**Key Classes**:

#### `GuessingStrategy` (Abstract Base Class)
```python
class GuessingStrategy(ABC):
    def __init__(self, settings: GameSettings)
    
    @abstractmethod
    def next_guess(self, history: List[GuessResult]) -> Code
    
    def reset(self) -> None
```

---

### 10. `strategies/simple_ai.py` - Simple AI Strategy

**Purpose**: Implement basic logical deduction algorithm

**Algorithm**:
1. Start with a diverse initial guess
2. Filter possible solutions based on feedback
3. Choose next guess from remaining possibilities
4. Use constraint satisfaction to eliminate impossible codes

**Key Methods**:
- `generate_all_possibilities()`: Create solution space
- `filter_possibilities()`: Remove inconsistent codes
- `score_guess()`: Evaluate guess quality

---

### 11. `ui/display.py` - Display Manager

**Purpose**: Handle all terminal output and formatting

**Key Classes**:

#### `Display`
```python
class Display:
    def show_welcome(self) -> None
    def show_game_settings(self, settings: GameSettings) -> None
    def show_round_header(self, round_num: int, total: int, maker: str, breaker: str) -> None
    def show_guess_result(self, attempt: int, guess: Code, feedback: Feedback) -> None
    def show_history(self, history: List[GuessResult]) -> None
    def show_round_result(self, result: RoundResult) -> None
    def show_final_scores(self, scoreboard: ScoreBoard) -> None
    def clear_screen(self) -> None
```

---

### 12. `ui/colors.py` - Color Management

**Purpose**: Define color representations and rendering

**Key Classes**:

#### `Color`
```python
class Color:
    def __init__(self, symbol: str, name: str, ansi_code: str, emoji: str)
```

#### `ColorSet`
```python
class ColorSet:
    def __init__(self, colors: List[Color])
    def get_by_symbol(self, symbol: str) -> Color
    def get_symbols(self) -> List[str]
    def render(self, symbol: str, use_emoji: bool = True) -> str
```

**Default Colors**:
- R (Red): 🔴 / ANSI Red
- G (Green): 🟢 / ANSI Green
- B (Blue): 🔵 / ANSI Blue
- Y (Yellow): 🟡 / ANSI Yellow
- P (Purple): 🟣 / ANSI Magenta
- O (Orange): 🟠 / ANSI Bright Red

---

### 13. `ui/input.py` - Input Handler

**Purpose**: Handle and validate user input

**Key Classes**:

#### `InputHandler`
```python
class InputHandler:
    def get_code(self, settings: GameSettings) -> Code
    def get_menu_choice(self, options: List[str]) -> int
    def get_yes_no(self, prompt: str) -> bool
    def validate_code_input(self, input_str: str, settings: GameSettings) -> Optional[List[str]]
```

**Validation**:
- Correct length
- Valid color symbols
- Duplicate checking (if disabled)
- Case insensitive

---

### 14. `config/settings.py` - Configuration

**Purpose**: Define configuration dataclasses

**Key Classes**:

#### `GameSettings`
```python
@dataclass
class GameSettings:
    code_length: int = 4
    num_colors: int = 6
    max_attempts: int = 10
    allow_duplicates: bool = True
    num_rounds: int = 5
    color_set: ColorSet = field(default_factory=lambda: ColorSet.default())
```

#### `GameResult`
```python
@dataclass
class GameResult:
    rounds: List[RoundResult]
    scoreboard: ScoreBoard
    winner: Optional[str]
```

#### `RoundResult`
```python
@dataclass
class RoundResult:
    round_number: int
    code_maker: str
    code_breaker: str
    secret_code: Code
    guess_history: List[GuessResult]
    code_broken: bool
    attempts_used: int
    points_awarded: int
```

#### `GuessResult`
```python
@dataclass
class GuessResult:
    guess: Code
    feedback: Feedback
    attempt_number: int
```

---

## Development Phases

### Phase 1: Core Foundation ✓
**Goal**: Set up project structure and basic classes

**Tasks**:
- [ ] Create project structure
- [ ] Set up pyproject.toml and packaging
- [ ] Implement configuration classes
- [ ] Create base player interface
- [ ] Write project documentation

**Deliverables**:
- Complete project skeleton
- Installable package
- Type-annotated interfaces

---

### Phase 2: Game Logic
**Goal**: Implement core game mechanics

**Tasks**:
- [ ] Implement Code class and validation
- [ ] Implement FeedbackCalculator with correct algorithm
- [ ] Create unit tests for feedback calculation
- [ ] Implement ScoreBoard
- [ ] Create GameEngine skeleton

**Test Coverage**: >90% for game logic

**Deliverables**:
- Working feedback system
- Tested code validation
- Score tracking

---

### Phase 3: User Interface
**Goal**: Build terminal UI components

**Tasks**:
- [ ] Implement ColorSet and color rendering
- [ ] Create Display class with all methods
- [ ] Implement InputHandler with validation
- [ ] Add input error messages
- [ ] Test UI components

**Deliverables**:
- Colorful terminal output
- Robust input handling
- User-friendly messages

---

### Phase 4: Human Player
**Goal**: Enable human gameplay

**Tasks**:
- [ ] Implement HumanPlayer class
- [ ] Integrate with InputHandler
- [ ] Create game mode selection menu
- [ ] Implement Human vs Human mode
- [ ] Test complete human gameplay flow

**Deliverables**:
- Fully playable Human vs Human mode
- End-to-end game flow

---

### Phase 5: AI Implementation
**Goal**: Create intelligent bot player

**Tasks**:
- [ ] Implement simple random strategy
- [ ] Design logical deduction algorithm
- [ ] Implement SimpleAI strategy
- [ ] Create BotPlayer class
- [ ] Test AI performance
- [ ] Optimize AI speed

**Success Criteria**:
- Bot solves in <10 attempts 95% of the time
- Response time <1 second per guess

**Deliverables**:
- Working bot player
- Human vs Bot modes

---

### Phase 6: CLI and Integration
**Goal**: Complete the application

**Tasks**:
- [ ] Implement CLI argument parsing
- [ ] Create main game loop
- [ ] Add debug mode
- [ ] Write integration tests
- [ ] Add examples

**Deliverables**:
- Complete CLI application
- Example scripts
- Full integration tests

---

### Phase 7: Polish and Documentation
**Goal**: Prepare for release

**Tasks**:
- [ ] Code review and refactoring
- [ ] Complete docstrings
- [ ] Write API documentation
- [ ] Create strategy guide
- [ ] Add edge case handling
- [ ] Performance optimization

**Quality Gates**:
- Test coverage >85%
- All type hints passing mypy
- Code formatted with black
- No flake8 warnings

**Deliverables**:
- Production-ready code
- Complete documentation
- Release v1.0.0

---

## Testing Strategy

### Unit Tests
**Coverage Target**: >90% for game logic

**Key Areas**:
- Feedback calculation (including edge cases)
- Code validation
- Score calculation
- AI strategy logic
- Input validation

**Test Cases**:
```python
# Feedback tests
test_all_correct()
test_all_wrong()
test_mixed_feedback()
test_duplicates_in_code()
test_duplicates_in_guess()
test_partial_duplicates()

# Code validation tests
test_valid_code()
test_invalid_length()
test_invalid_colors()
test_duplicates_when_disabled()

# Scoring tests
test_perfect_score()
test_zero_score()
test_partial_score()
test_code_not_broken()
```

### Integration Tests
**Focus**: End-to-end game flows

**Scenarios**:
- Complete human vs human game
- Bot vs bot game
- Early win scenario
- Loss scenario (max attempts)
- Multi-round game

### Manual Testing Checklist
- [ ] Color display on different terminals
- [ ] Input edge cases
- [ ] Game flow feels smooth
- [ ] Error messages are helpful
- [ ] Bot makes reasonable guesses

---

## Code Standards

### Style Guide
- **PEP 8**: Follow Python style guide
- **Black**: Auto-format all code
- **Line Length**: 100 characters max
- **Import Order**: stdlib, third-party, local

### Type Hints
- All public functions must have type hints
- Use `Optional`, `List`, `Dict` from typing
- Run mypy in strict mode

### Documentation
- Docstrings for all public classes and methods
- Use Google style docstrings
- Include examples for complex functions

### Example Docstring
```python
def calculate_feedback(secret: Code, guess: Code) -> Feedback:
    """Calculate feedback pegs for a guess.
    
    Args:
        secret: The secret code to compare against
        guess: The player's guess
        
    Returns:
        Feedback object with black and white peg counts
        
    Example:
        >>> secret = Code(['R', 'G', 'B', 'Y'])
        >>> guess = Code(['R', 'B', 'G', 'Y'])
        >>> feedback = calculate_feedback(secret, guess)
        >>> print(feedback)  # 2 black, 2 white
    """
```

### Git Workflow
- Feature branches: `feature/description`
- Commit messages: Conventional Commits format
- PR required for main branch
- All tests must pass

---

## Future Enhancements

### Version 1.1
- [ ] Additional AI strategies (Knuth's algorithm)
- [ ] Difficulty levels (easy/medium/hard)
- [ ] Game statistics tracking
- [ ] Hint system

### Version 1.2
- [ ] Save/load game state
- [ ] Replay mode
- [ ] Custom color sets
- [ ] Timer mode

### Version 2.0
- [ ] Network multiplayer
- [ ] Web interface
- [ ] Tournament mode
- [ ] Achievement system

### Community Requested
- [ ] Colorblind-friendly symbols
- [ ] Sound effects
- [ ] ASCII art enhancements
- [ ] Localization support

---

## Performance Considerations

### AI Optimization
- Pre-compute possible solutions
- Use efficient filtering algorithms
- Cache repeated calculations
- Target <1 second per guess

### Memory Usage
- Keep solution space manageable
- Clear history after rounds
- Avoid unnecessary object creation

### Terminal Performance
- Minimize screen clearing
- Batch output when possible
- Handle slow terminals gracefully

---

## Security Considerations

### Input Validation
- Sanitize all user input
- Prevent buffer overflow in inputs
- Handle malicious input gracefully

### Code Quality
- No eval() or exec() usage
- Validate all file paths (if added)
- Handle exceptions properly

---

## Accessibility

- Support terminal readers
- Provide symbol alternatives to emoji
- Clear error messages
- Keyboard-only navigation
- Configurable output verbosity

---

## Success Metrics

### Technical
- Test coverage >85%
- Zero critical bugs
- <1s response time for AI
- Works on Windows, Mac, Linux

### User Experience
- Clear instructions
- Intuitive controls
- Helpful error messages
- Engaging gameplay

### Code Quality
- Clean architecture
- Well documented
- Easy to extend
- Maintainable

---

## Timeline Estimate

| Phase | Duration | Dependencies |
|-------|----------|--------------|
| Phase 1 | 1 day | None |
| Phase 2 | 2 days | Phase 1 |
| Phase 3 | 2 days | Phase 1 |
| Phase 4 | 1 day | Phases 2, 3 |
| Phase 5 | 3 days | Phases 2, 3 |
| Phase 6 | 1 day | Phases 4, 5 |
| Phase 7 | 2 days | Phase 6 |

**Total**: ~12 days for v1.0.0

---

## Questions & Decisions

### Resolved
- ✅ Use pure Python (no external dependencies)
- ✅ Terminal-only interface
- ✅ Support both human and bot players
- ✅ Use emoji for visual appeal

### Pending
- Color rendering fallback strategy?
- Maximum number of colors to support?
- AI difficulty levels in v1.0?

---

This development plan is a living document and will be updated as the project evolves.
