import math
import random

#  Tic Tac Toe Game with Minimax Algorithm


# Create empty board
board = [" " for _ in range(9)]

# Display the board
def print_board():
    print("\n")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---|---|---")
    print("\n")

# Check if a player has won
def check_winner(player):
    winning_combinations = [
        [0,1,2], [3,4,5], [6,7,8],   # rows
        [0,3,6], [1,4,7], [2,5,8],   # columns
        [0,4,8], [2,4,6]             # diagonals
    ]
    return any(all(board[i] == player for i in combo) for combo in winning_combinations)

# Check if the game is draw
def check_draw():
    return " " not in board

# Minimax Algorithm for AI decision-making
def minimax(is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if check_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

# AI move using minimax
def ai_move():
    best_score = -math.inf
    best_move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    if best_move is not None:
        board[best_move] = "O"

# Human move 
def human_move():
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] == " ":
                board[move] = "X"
                break
            else:
                print("Invalid move! Try again.")
        except ValueError:
            print("Please enter numbers only!")

# Game start
print("=" * 50)
print("TIC TAC TOE AI GAME")
print("=" * 50)

player_name = input("Enter your name: ")
print(f"\nHello {player_name}! You are ❌")
print("AI is ⭕")
print("Beat the AI")

# Main game loop
while True:
    print_board()
    human_move()

    if check_winner("X"):
        print_board()
        print(f"{player_name} Wins!")
        break
    if check_draw():
        print_board()
        print("It's a Draw!")
        break

    print("AI is thinking...")
    ai_move()

    if check_winner("O"):
        print_board()
        print("AI Wins!")
        break
    if check_draw():
        print_board()
        print("It's a Draw!")
        break
