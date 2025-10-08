"""Entry point for running mastermind as a module.

Usage:
    python -m mastermind
    python -m mastermind --pegs 5 --colors 8
"""

from mastermind.cli import main

if __name__ == "__main__":
    main()
