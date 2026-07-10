def game(player1:str, player2:str):
    winner = ""
    ans1 = player1.lower()
    ans2 = player2.lower()
    if ans1 == "rock":
        if ans2 == "scissors":
            winner = "player1"
        elif ans2 == "paper":
            winner = "player2"
        else:
            winner = "none"
    elif ans1 == "scissors":
        if ans2 == "paper":
            winner = "player1"
        elif ans2 == "rock":
            winner = "player2"
        else:
            winner = "none"
    elif ans1 == "paper":
        if ans2 == "rock":
            winner = "player1"
        elif ans2 == "scissors":
            winner = "player2"
        else:
            winner = "none"
    return winner
player1_turn = input("Rock, Paper or Scissors?\n")
player2_turn = input("Rock, Paper or Scissors?\n")
print(f"{game(player1_turn, player2_turn)} won")
