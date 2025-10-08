# Mastermind — Terminal Puzzle Game

A classic **code-breaking puzzle** implemented for the terminal using pure **Python**.  
Test your logic and deduction skills by cracking secret codes, or challenge a friend in a battle of wits!

---

## 🧩 Overview

**Mastermind** is a logic-based code-breaking game with roots dating back to the 1970s.  

In each round:
1. The **Code-Maker** (human or bot) creates a secret sequence of colored pegs
2. The **Code-Breaker** (human or bot) attempts to guess the pattern within a limited number of tries
3. After each guess, feedback is provided to guide the next attempt

After each guess, you receive feedback:
- **Black pegs (●)** — Correct color in the correct position  
- **White pegs (○)** — Correct color but in the wrong position

The feedback pegs are given in no particular order, adding an extra layer of challenge!

---

## 🎮 Game Modes

### Human vs Human
Two players compete against each other:
- Players alternate roles between Code-Maker and Code-Breaker
- The Code-Maker manually creates the secret code
- Points are awarded based on how difficult it was to break the code

### Human vs Bot
Play against an AI opponent:
- Choose to be the Code-Maker or Code-Breaker
- When the bot is the Code-Maker, it generates a random secret code
- When the bot is the Code-Breaker, it uses logical deduction to solve your code

---

## 🕹️ Game Rules

### Configuration Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| PEGS | 4 | Number of positions in the secret code |
| COLORS | 6 | Number of available colors/symbols |
| MAX_TRIES | 10 | Number of guesses allowed per round |
| DUPLICATES | Allowed | Whether colors can repeat in the code |
| ROUNDS | 5 | Number of rounds to play |

### Available Colors

The game uses 6 distinct colors by default:
- 🔴 **Red (R)**
- 🟢 **Green (G)**  
- 🔵 **Blue (B)**
- 🟡 **Yellow (Y)**
- 🟣 **Purple (P)**
- 🟠 **Orange (O)**

### Gameplay Flow

1. **Setup**: Choose game mode and configure parameters (or use defaults)
2. **Code Creation**: The Code-Maker creates a secret code
3. **Guessing Phase**: 
   - The Code-Breaker enters a guess (e.g., "RGYB")
   - Feedback is immediately displayed
   - The guess history is shown for reference
4. **Round End**: 
   - Round ends when code is cracked or attempts run out
   - Points are awarded to the Code-Maker
5. **Next Round**: Players switch roles (if applicable)
6. **Game End**: After all rounds, the player with the highest score wins!

### Scoring System

Points are awarded to the **Code-Maker** based on the Code-Breaker's performance:

- **Code not broken**: 10 points
- **Broken on attempt 10**: 9 points
- **Broken on attempt 9**: 8 points
- **...**
- **Broken on attempt 2**: 1 point
- **Broken on attempt 1**: 0 points

This incentivizes creating challenging but fair codes.

---

## 🚀 Installation

### Requirements
- Python 3.8 or higher
- No external dependencies required (pure Python!)

### Install from Source

```bash
# Clone the repository
git clone https://github.com/yourusername/mastermind.git
cd mastermind

# Install the package
pip install -e .
```

---

## 🎯 How to Play

### Quick Start

```bash
# Start the game with default settings
python -m mastermind

# Or if installed
mastermind
```

### Command Line Options

```bash
# Configure game parameters
mastermind --pegs 5 --colors 8 --tries 12 --rounds 3

# Disable duplicate colors
mastermind --no-duplicates

# Start directly in a specific mode
mastermind --mode bot

# Show help
mastermind --help
```

### Example Gameplay

```
===========================================
    🎮  MASTERMIND  🎮
===========================================

Select Game Mode:
1. Human vs Human
2. Human vs Bot (You break)
3. Human vs Bot (You make)

Your choice: 2

Game Settings:
- Code length: 4 pegs
- Available colors: 6 (R, G, B, Y, P, O)
- Max attempts: 10
- Duplicates: Allowed
- Rounds: 5

===========================================
           ROUND 1 / 5
Code-Maker: Bot  |  Code-Breaker: You
===========================================

The bot has created a secret code!
Try to crack it...

Attempt 1/10
Enter your guess (4 colors): RRGB

   Guess: 🔴 🔴 🟢 🔵
Feedback: ● ○

Attempt 2/10
Enter your guess (4 colors): RGYP

   Guess: 🔴 🟢 🟡 🟣
Feedback: ● ●

...
```

---

## 🎨 Features

- ✅ **Pure Python**: No external dependencies required
- ✅ **Colorful Interface**: Terminal colors for enhanced visual feedback
- ✅ **Multiple Game Modes**: Human vs Human, Human vs Bot
- ✅ **Configurable**: Customize pegs, colors, attempts, and more
- ✅ **Smart AI**: Bot uses logical deduction strategies
- ✅ **Score Tracking**: Competitive scoring across multiple rounds
- ✅ **Input Validation**: Helpful error messages for invalid inputs
- ✅ **Game History**: View all previous guesses and feedback

---

## 🧠 Strategy Tips

### For Code-Breakers
1. Start with a diverse first guess to gather maximum information
2. Pay attention to the feedback pattern—both ● and ○ are valuable
3. Eliminate possibilities systematically
4. Remember: feedback order doesn't correspond to guess position order

### For Code-Makers (Human vs Human)
1. Consider using less common color combinations
2. Strategic use of duplicates can increase difficulty
3. Balance challenge with fairness—impossible codes aren't fun!

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=mastermind tests/

# Run specific test file
pytest tests/test_game.py
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📄 License

Licensed under the **MIT License**.  
See [`LICENSE`](LICENSE) for details.

---

## 🙏 Acknowledgments

Inspired by the classic Mastermind board game created by Mordecai Meirowitz in 1970.
