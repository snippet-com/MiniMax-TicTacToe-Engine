def create_board():
    """Return a new empty 3x3 board (list of lists)."""
    return [[" " for _ in range(3)] for _ in range(3)]


def place(board, row: int, col: int, player: str) -> None:
    """Put a player's mark on the board."""
    board[row][col] = player


def undo(board, row: int, col: int) -> None:
    """Clear a cell (used by minimax)."""
    board[row][col] = " "


def is_full(board) -> bool:
    return all(board[i][j] != " " for i in range(3) for j in range(3))


def check_winner(board, player: str) -> bool:
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False


def empty_positions(board):
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                yield (i, j)


def board_to_string(board) -> str:
    lines = []
    for i, row in enumerate(board):
        lines.append(" | ".join(row))
        if i < 2:
            lines.append("--+---+--")
    return "\n".join(lines)
