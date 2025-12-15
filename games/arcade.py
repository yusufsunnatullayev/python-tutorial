import sys
from games.rps import rps
from games.guess_number import guess_number

def play_game(name="Player 1"):
    player_choice = input("\nPlease choose \n1 for Rock Paper Scissors, \n2 for Guess Number, \nx for Exit\n")
    
    if player_choice not in ['1', '2', 'x']:
        return play_game()
    
    if player_choice == '1':
        play_rps = rps(name)
        return play_rps()
    elif player_choice == '2':
        play_gues_number = guess_number(name)
        return play_gues_number()
    else:
        print("\nSee you next time!\n")
        sys.exit(f"Bye {name}! 👋")
        
        
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Provides a personalized game experience."
    )

    parser.add_argument(
        '-n', '--name', metavar='name',
        required=True, help='The name of the person playing the game.'
    )

    args = parser.parse_args()

    print(f"\n{args.name}, welcome to the Arcade! 🤖")

    play_game(args.name)
