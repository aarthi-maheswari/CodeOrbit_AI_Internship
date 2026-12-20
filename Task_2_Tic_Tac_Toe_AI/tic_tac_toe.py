
board = [" " for i in range(9)]

def display_board():
    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---|---|---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---|---|---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner(player):
    win_positions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for position in win_positions:
        if (board[position[0]] == player and
            board[position[1]] == player and
            board[position[2]] == player):
            return True

    return False


def computer_move():

    for player in ["O", "X"]:
        for i in range(9):
            if board[i] == " ":
                board[i] = player

                if check_winner(player):
                    board[i] = "O"
                    return

                board[i] = " "

    if board[4] == " ":
        board[4] = "O"
        return

    corners = [0, 2, 6, 8]

    for i in corners:
        if board[i] == " ":
            board[i] = "O"
            return

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            return


def play_game():
    print("================================")
    print("       WELCOME TO TIC-TAC-TOE")
    print("================================")
    print("You are X and Computer is O")
    print("Enter positions from 1 to 9")

    while True:
        display_board()

        try:
            move = int(input("Enter your position (1-9): ")) - 1
        except ValueError:
            print("Please enter a valid number.")
            continue

        if move < 0 or move > 8:
            print("Choose a position between 1 and 9.")
            continue

        if board[move] != " ":
            print("This position is already occupied. Try again.")
            continue

        board[move] = "X"

        if check_winner("X"):
            display_board()
            print("Congratulations! You won!")
            break

        if " " not in board:
            display_board()
            print("The game is a draw!")
            break

        computer_move()
        print("Computer played:")

        if check_winner("O"):
            display_board()
            print("Computer wins! Better luck next time.")
            break

        if " " not in board:
            display_board()
            print("The game is a draw!")
            break


play_game()
