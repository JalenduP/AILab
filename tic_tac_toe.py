import math

# Initialize the board with 9 empty spaces
board = [' ' for _ in range(9)]

def print_board(board):
    print("\n")
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print(' | '.join(row))
        if row != board[6:9]:
            print('-' * 9)
    print("\n")

def check_win(board, player):
    """Checks if the specified player has won."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def check_draw(board):
    """Checks if the board is full and there is no winner."""
    return ' ' not in board

def get_available_moves(board):
    """Returns a list of empty spots on the board."""
    return [i for i, spot in enumerate(board) if spot == ' ']

def minimax(board, depth, is_maximizing):
    """
    The Minimax algorithm.
    Evaluates all possible future board states to find the best move.   it is Just like back tracking
    """
    # Base cases: Check for terminal states (win, lose, or draw)
    if check_win(board, 'O'):
        return 1
    elif check_win(board, 'X'):
        return -1
    elif check_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in get_available_moves(board):
            board[move] = 'O'  # Simulate AI move
            score = minimax(board, depth + 1, False)
            board[move] = ' '  # Undo the move
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in get_available_moves(board):
            board[move] = 'X'  # Simulate human move
            score = minimax(board, depth + 1, True)
            board[move] = ' '  # Undo the move
            best_score = min(score, best_score)
        return best_score

def best_move(board):
    """Calculates the best possible move for the AI using Minimax."""
    best_score = -math.inf
    move_to_make = -1
    
    for move in get_available_moves(board):
        board[move] = 'O'
        score = minimax(board, 0, False)
        board[move] = ' '
        
        if score > best_score:
            best_score = score
            move_to_make = move
            
    return move_to_make

def play_game():
    print("Welcome to Tic-Tac-Toe against Minimax AI!")
    print("You are 'X' and the AI is 'O'.")
    print("Board positions are 0-8 as shown below:\n")
    
    # Show positions reference
    reference_board = [str(i) for i in range(9)]
    for row in [reference_board[i*3:(i+1)*3] for i in range(3)]:
        print(' | '.join(row))
        if row != reference_board[6:9]:
            print('-' * 9)
    print("\nLet's begin!")
    
    while True:
        # Human's Turn
        human_move = -1
        while human_move not in get_available_moves(board):
            try:
                human_move = int(input("Enter your move (0-8): "))
                if human_move not in get_available_moves(board):
                    print("Invalid move. Spot is taken or out of bounds.")
            except ValueError:
                print("Please enter a valid number between 0 and 8.")
                
        board[human_move] = 'X'
        
        if check_win(board, 'X'):
            print_board(board)
            print("You win! (Wait, this shouldn't be mathematically possible...)")
            break
        elif check_draw(board):
            print_board(board)
            print("It's a draw!")
            break
            
        # AI's Turn
        print("\nAI is calculating its move...")
        ai_move = best_move(board)
        board[ai_move] = 'O'
        print_board(board)
        
        if check_win(board, 'O'):
            print("AI wins!")
            break
        elif check_draw(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    play_game() 