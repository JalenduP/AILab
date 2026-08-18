def check_winner(board):
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] != '-':
            return row[0]

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != '-':
            return board[0][col]

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != '-':
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != '-':
        return board[0][2]

    # Check draw
    for row in board:
        if '-' in row:
            return "Game Not Finished"

    return "Draw"


# Input Board
board = []

print("Enter the Tic-Tac-Toe board (3 rows):")
for i in range(3):
    row = input().split()
    board.append(row)

result = check_winner(board)

if result == "X":
    print("Winner is X")
elif result == "O":
    print("Winner is O")
else:
    print(result)