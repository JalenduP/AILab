def check_winner(board):
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != ' ':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != ' ':
            return board[0][i]
    
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]
    
    return "Draw" if all(cell != ' ' for row in board for cell in row) else "Ongoing"

# Example 3x3 Board Input
board = [
    ['X', 'O', 'X'],
    ['O', 'X', 'O'],
    ['O', ' ', 'X']
]

result = check_winner(board)
print(f"Game Status: {result}")