import pytest
from board_api import create_board, place, check_winner
from ai_api import compute_best_move


def test_check_winner_row():
    b = create_board()
    place(b, 0, 0, "X")
    place(b, 0, 1, "X")
    place(b, 0, 2, "X")
    assert check_winner(b, "X") is True

def test_ai_finds_winning_move():
    b = create_board()
    place(b, 0, 0, "O")
    place(b, 0, 1, "O")
    move, paths = compute_best_move(b)
    assert move == (0, 2)

def test_ai_blocks_player_win():
    b = create_board()
    place(b, 1, 0, "X")
    place(b, 1, 1, "X")
    move, paths = compute_best_move(b)
    assert move == (1, 2)
