import random
def ai_move(last_player_move):
    if last_player_move is None:
        return random.choice(["rock", "paper", "scissors"])
    beats = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
    return beats[last_player_move]
def rps():
    print("Welcome to Rock-Paper-Scissors!")
    last_player = None
    while True:
        player = input("Your move (rock/paper/scissors or quit): ").lower()
        if player == "quit":
            print("Thanks for playing!")
            break
        if player not in ["rock", "paper", "scissors"]:
            print("Invalid move.")
            continue
        ai = ai_move(last_player)
        print("AI chose:", ai)
        if player == ai:
            print("It's a tie!")
        elif (player == "rock" and ai == "scissors") or \
             (player == "paper" and ai == "rock") or \
             (player == "scissors" and ai == "paper"):
            print("You win!")
        else:
            print("AI wins!")
        last_player=player
rps()