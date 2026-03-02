import math
from board_api import check_winner, is_full, empty_positions, place, undo


def minimax(board, is_maximizing: bool):
    """Return (score, paths) for the given board state."""
    paths = 1

    if check_winner(board, "O"):
        return 1, paths
    if check_winner(board, "X"):
        return -1, paths
    if is_full(board):
        return 0, paths

    if is_maximizing:
        best_score = -math.inf
        total_paths = paths
        for (i, j) in empty_positions(board):
            place(board, i, j, "O")
            score, p = minimax(board, False)
            undo(board, i, j)
            total_paths += p
            if score > best_score:
                best_score = score
        return best_score, total_paths
    else:
        best_score = math.inf
        total_paths = paths
        for (i, j) in empty_positions(board):
            place(board, i, j, "X")
            score, p = minimax(board, True)
            undo(board, i, j)
            total_paths += p
            if score < best_score:
                best_score = score
        return best_score, total_paths


def compute_best_move(board):
    """Return (move, paths) where move is (i,j) for AI's best choice.

    This function first looks for an immediate winning move for O. If none is
    available it checks whether X has a winning move next and blocks it. Only if
    neither condition applies does it fall back to the recursive minimax search.
    """
    # immediate win for AI
    for (i, j) in empty_positions(board):
        place(board, i, j, "O")
        if check_winner(board, "O"):
            undo(board, i, j)
            return (i, j), 1
        undo(board, i, j)

    # immediate block of player
    for (i, j) in empty_positions(board):
        place(board, i, j, "X")
        if check_winner(board, "X"):
            undo(board, i, j)
            return (i, j), 1
        undo(board, i, j)

    # fallback to minimax
    best_score = -math.inf
    best_move = None
    total_paths = 0

    for (i, j) in empty_positions(board):
        place(board, i, j, "O")
        score, p = minimax(board, False)
        undo(board, i, j)
        total_paths += p
        if score > best_score:
            best_score = score
            best_move = (i, j)

    return best_move, total_paths
