import sys
import random

def guess_number(name='Player 1'):
    game_count = 0
    user_wins = 0
    computer_wins = 0
    
    def play_guess_number():
        nonlocal game_count
        nonlocal user_wins
        nonlocal computer_wins
        
        playerChoice = input('\nCan you guess, which number I am thinking of 1, 2 or 3\n')
        
        if playerChoice not in ['1', '2', '3']:
            return play_guess_number()
        
        computerChoice = random.choice('123')
        
        player = int(playerChoice)
        computer = int(computerChoice)
        
        print(f"\nYou chose: {player}")
        print(f"\nComputer chose: {computer}")
        
        def decide_winner(player, computer):
            nonlocal user_wins
            nonlocal computer_wins
            nonlocal game_count
            if player == computer:
                user_wins += 1
                game_count += 1
                return f"👍 You won!"
            else:
                computer_wins += 1
                game_count += 1
                return f"😔 Computer won, sorry!"
            
        winner = decide_winner(player, computer)
        print(f"\n{winner}")
        
        print(f"\nGame count: {game_count}")
        print(f"You won: {user_wins}")
        print(f"Computer won: {computer_wins}")
        
        print('\nPlay again?')
        
        while True:
            play_again = input("\nEnter Y for Yes, Q for Quit\n")
            if play_again.lower() == 'y' or play_again.lower() == 'q':
                break
            
        if play_again == 'y':
            return play_guess_number()
        else:
            print("\n🎉🎉🎉🎉")
            print("Thank you for playing!\n")
            if __name__ == '__main__':
                sys.exit(f"Bye {name}! 👋")
            else:
                return
    
    return play_guess_number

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

    guess_number_game = guess_number(args.name)
    guess_number_game()