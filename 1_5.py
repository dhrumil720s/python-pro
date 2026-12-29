import random
def get_choices():
    player_choice = input("Enter a Choice (Rock, Paper, scissor): ")
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    return player_choice, computer_choice
def check_win(player, computer):
    if player == computer:
        return "Its a tie "
    elif player == "Rock":
        if computer == "Scissors":
            return "ROCK CRACKS SCISSORS"
        else:
            return "Paper HUGS Rock"
    elif player == "Paper":
        if computer == "Scissors":   
            return "Scissors SMASHES Paper "
        else:
            return "Rock dies to paper"
player, computer = get_choices()
result = check_win(computer, player)
print(result)




