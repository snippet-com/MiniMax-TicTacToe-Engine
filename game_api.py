from board_api import create_board, place, board_to_string
from ai_api import compute_best_move


def print_board(board):
    print("\n" + board_to_string(board) + "\n")


def player_move(board, row, col):
    if board[row][col] != " ":
        raise ValueError("Cell already taken")
    place(board, row, col, "X")


def ai_move(board):
    move, paths = compute_best_move(board)
    if move:
        place(board, move[0], move[1], "O")
    return paths


def run_game():
    board = create_board()
    print("Welcome to Tic Tac Toe with API")
    print("You are X, AI is O")
    print("Enter your move as row and column (e.g. 1 2 for top-middle)")
    print_board(board)

    while True:
        while True:
            try:
                move = input("Your move (row col): ").split()
                if len(move) != 2:
                    print("Enter row and column separated by space!")
                    continue
                row, col = int(move[0]) - 1, int(move[1]) - 1
                if row not in range(3) or col not in range(3):
                    print("Invalid position! Choose from 1 to 3.")
                    continue
                player_move(board, row, col)
                break
            except ValueError as e:
                print(e)

        print_board(board)
        from board_api import check_winner, is_full

        if check_winner(board, "X"):
            print("You win!")
            break
        if is_full(board):
            print("It's a draw!")
            break

        print("AI is thinking...")
        paths = ai_move(board)
        print(f" AI explored {paths} paths before choosing its move.")
        print_board(board)

        if check_winner(board, "O"):
            print("AI wins!")
            break
        if is_full(board):
            print("It's a draw!")
            break
