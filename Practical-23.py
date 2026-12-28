
# Practical 23
# Tic-Tac-Toe using Min-Max Algorithm

import math

board = [" "] * 9


def print_board():
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("--+---+--")
    print()


def check_winner(player):
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


def is_draw():
    return " " not in board


def minimax(is_maximizing):

    if check_winner("O"):
        return 1

    if check_winner("X"):
        return -1

    if is_draw():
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


def computer_move():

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


# Main Program
print("TIC-TAC-TOE USING MINIMAX")
print("------------------------")
print("You are X and Computer is O.")
print("Enter positions from 1 to 9.")

while True:

    print_board()

    try:
        move = int(input("Enter your move (1-9): ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        continue

    if move < 0 or move > 8 or board[move] != " ":
        print("Invalid move! Try again.")
        continue

    board[move] = "X"

    if check_winner("X"):
        print_board()
        print("Congratulations! You win!")
        break

    if is_draw():
        print_board()
        print("Game Draw!")
        break

    print("Computer is thinking...")
    computer_move()

    if check_winner("O"):
        print_board()
        print("Computer wins!")
        break

    if is_draw():
        print_board()
        print("Game Draw!")
        break
