"""Example with custom game configuration.

Shows how to customize game parameters.
"""

# TODO: Add example code once implementation is complete
# from mastermind import GameEngine, GameSettings
# from mastermind.players import HumanPlayer, BotPlayer
# from mastermind.ui import Display, InputHandler, ColorSet
# 
# def main():
#     # Custom settings: 5 pegs, 8 colors, 12 attempts, no duplicates
#     settings = GameSettings(
#         code_length=5,
#         num_colors=8,
#         max_attempts=12,
#         allow_duplicates=False,
#         num_rounds=3
#     )
#     
#     display = Display()
#     input_handler = InputHandler()
#     
#     player1 = HumanPlayer("Alice", input_handler)
#     player2 = HumanPlayer("Bob", input_handler)
#     
#     engine = GameEngine(settings, player1, player2)
#     result = engine.run()
#     
#     display.show_final_scores(result.scoreboard)
# 
# if __name__ == "__main__":
#     main()
