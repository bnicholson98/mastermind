# Mastermind — Terminal Puzzle Game

A classic **code-breaking puzzle** implemented for the terminal using pure **Python**.  
Try to guess the secret code before you run out of attempts! Clean, colorful, and fully configurable.

---

## 🧩 Overview

**Mastermind** is a logic-based code-breaking game.  
The player (code-maker) randomly selects a secret sequence of colored pegs (or symbols),  
and the guessing player's goal (codebreaker) is to guess the exact pattern within a limited number of tries.

After each guess, you receive feedback:
- **Black pegs** — Correct color in the correct position  
- **White pegs** — Correct color but in the wrong position

Your mission? Crack the code before you run out of guesses!

---

## 🕹️ Gameplay Rules

| Parameter | Default | Description |
|------------|----------|-------------|
| PEGS | 4 | Number of positions in the secret code |
| COLORS | 6 | Number of available colors/symbols |
| MAX_TRIES | 10 | Number of guesses allowed |
| DUPLICATES | Allowed | Whether colors can repeat |

**Input:**  
Enter your guess

**Feedback:**
- `●` — Correct color, correct position  
- `○` — Correct color, wrong position  

Feedback should be in no particular order.

You win when all pegs are correct!

## Scoring

The code-maker receives the number of points depending on how many attempts it took the codebreaker to guess correctly. After a pre-determined number of rounds, the player with the highest score wins.

---

## 🧱 Project Structure

```
mastermindl/
├── README.md
├── requirements.txt
├── pyproject.toml
├── src/
│   ├── __init__.py
│   ├── cli.py          # CLI entrypoint
│   ├── game.py         # Core game logic
│   ├── ui.py           # Terminal interface and color handling
│   ├── ai_solver.py    # Optional AI logic
│   └── config.py       # Settings and defaults
├── tests/
└── examples/
    └── 
```

---

## 📄 License

Licensed under the **MIT License**.  
See [`LICENSE`](LICENSE) for details.
