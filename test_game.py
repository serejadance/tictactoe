from game import check_winner, make_move


def test_x_wins_row():
    board = ["X", "X", "X", "O", "O", " ", " ", " ", " "]
    assert check_winner(board) == "X"


def test_o_wins_column():
    board = ["X", "O", "X", " ", "O", " ", " ", "O", "X"]
    assert check_winner(board) == "O"


def test_x_wins_diagonal():
    board = ["X", "O", " ", " ", "X", "O", " ", " ", "X"]
    assert check_winner(board) == "X"


def test_o_wins_anti_diagonal():
    board = ["X", "X", "O", "X", "O", " ", "O", " ", " "]
    assert check_winner(board) == "O"


def test_draw():
    board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    assert check_winner(board) == "draw"


def test_no_winner():
    board = ["X", " ", "O", " ", "X", " ", "O", " ", " "]
    assert check_winner(board) is None


def test_make_move_valid():
    board = [" "] * 9
    assert make_move(board, 4, "X") is True
    assert board[4] == "X"


def test_make_move_occupied():
    board = ["X", " ", " ", " ", " ", " ", " ", " ", " "]
    assert make_move(board, 0, "O") is False


def test_make_move_out_of_range():
    board = [" "] * 9
    assert make_move(board, 9, "X") is False
    assert make_move(board, -1, "X") is False
