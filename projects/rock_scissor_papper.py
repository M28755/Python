import random

CHOICE = ("r", "s", "p")

def play():
    user_input = input("\n 'r' for Rock \n 's' for scissors \n 'p' for Paper \n 'q' Quit the game \n What is your choice ").strip().lower()
    computer = random.choice(CHOICE)
   
   

    if(user_input == 'q'):
      return print("Thanks...")

    if user_input not in CHOICE:
        return print("Invalid input...")
      
    print(f"You: {user_input} vs Computer: {computer}")
    if(user_input == computer):
        return print("You have tie")
    if(you_win(user_input, computer)):
        return print("You have won the game")

  
def you_win(player,opponent ):
    # r > s, s > p , p > r
    if((player == 'r' and opponent == 's' ) or (player == 's' and opponent == 'p' ) or (player == 'p' and opponent == 'r')):
        return True

play()
  