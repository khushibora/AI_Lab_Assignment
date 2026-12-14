
board = [" " for _ in range(9)]

def display():
    print()
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        if i < 6:
            print("-+-+-")
    print()


def check_winner(player):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


player = "X"

while True:
    display()

    try:
        move = int(input(f"Player {player}, enter position (1-9): "))
    except ValueError:
        print("Enter a number!")
        continue

    if move < 1 or move > 9 or board[move-1] != " ":
        print("Invalid move!")
        continue

    board[move-1] = player

    if check_winner(player):
        display()
        print(player, "wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    player = "O" if player == "X" else "X"
