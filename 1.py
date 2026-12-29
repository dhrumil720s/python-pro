import random
def display_choices():
    grace_choice = input("enter a choice(rock , paper , scissor:").lower()
    option = ["rock" , "paper" , "scissor"]
    rocky_choice = random.choice(option)
    return rocky_choice, grace_choice

def check_win(grace, rocky):
    if grace == rocky:
        return "It's a tie!"
    elif grace == "rock":
        if rocky == "scissor":
            return "Rock smashes scissor! You win!"
        else:
            return "Paper covers rock! You lose."
    elif grace == "paper":
        if rocky == "rock":
            return "Paper covers rock! You win!"
        else:
            return "Scissor cuts paper! You lose."
    elif grace == "scissor": # Changed from "scissors" to match your list
        if rocky == "paper":
            return "Scissor cuts paper! You win!"
        else:
            return "Rock smashes scissor! You lose."
grace, rocky = display_choices()
result = check_win(grace, rocky)
print(result)    