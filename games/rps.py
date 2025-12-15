import sys
import random
from enum import Enum

def rps(name='Player 1'):
    game_count = 0
    user_wins = 0
    computer_wins = 0
    tie_game = 0

    def play_rps():
          nonlocal game_count
          nonlocal user_wins
          nonlocal computer_wins
          nonlocal tie_game
          nonlocal name

          class RPS(Enum):
            ROCK = 1
            PAPER = 2
            SCISSORS = 3

          playerChoice = input(f"\nPlease enter: \n\n1 for Rock, \n2 for Paper, \n3 for Scissors\n")

          if playerChoice not in ['1', '2', '3']:
              return play_rps()
          
          computerChoice = random.choice('123')

          player = int(playerChoice)
          computer = int(computerChoice)

          print(f"\n{name}, you chose {str(RPS(player)).replace('RPS.', '').title()}.")
          print(
            f"Computer chose {str(RPS(computer)).replace('RPS.', '').title()}.\n"
        )
          
          def decide_winner(player, computer):
            nonlocal user_wins
            nonlocal computer_wins
            nonlocal tie_game
            if player == 1 and computer == 3:
              user_wins += 1
              return "🎉 You won!"
            elif player == 2 and computer == 1:
              user_wins += 1
              return "🎉 You won!"
            elif player == 3 and computer == 2:
              user_wins += 1
              return "🎉 You won!"
            elif player == computer:
              tie_game += 1
              return "😲 Tie game!"
            else:
              computer_wins += 1
              return "🖥️ Computer won!, sorry!"
          
          winner = decide_winner(player, computer)
          print(f"\n{winner}")
          
          game_count += 1
          
          print(f"\nGame count: {game_count}")
          print(f"\nUser wins: {user_wins}")
          print(f"\nComputer wins: {computer_wins}")
          print(f"\nTie game: {tie_game}")
          
          print('\nPlay again?')
          
          while True:
            play_again = input('\nPlease enter, Y for Yes, Q for Qiut \n')
            if play_again.lower() == 'y' or play_again.lower() == 'q':
              break
            
          if play_again.lower() == 'y':
            return play_rps()
          else:
            print("\n🎉🎉🎉🎉")
            print("Thank you for playing!\n")
            if __name__ == '__main__':
             sys.exit(f"Bye {name}! 👋")
            else:
              return
               

    return play_rps

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Provides a personalized game experience."
    )

    parser.add_argument(
        '-n', '--name', metavar='name',
        required=False, help='The name of the person playing the game.'
    )

    args = parser.parse_args()

    rock_paper_scissors = rps(args.name)
    rock_paper_scissors()