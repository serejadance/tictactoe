def print_board(board):
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---------")


def check_winner(board):
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6],
    ]
    for a, b, c in lines:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    if " " not in board:
        return "draw"
    return None


def make_move(board, position, player):
    if position < 0 or position > 8:
        return False
    if board[position] != " ":
        return False
    board[position] = player
    return True


def player_move(board, player):
    while True:
        try:
            pos = int(input(f"Player {player}, enter position (1-9): ")) - 1
            if make_move(board, pos, player):
                break
            else:
                print("Invalid move, try again.")
        except ValueError:
            print("Enter a number from 1 to 9.")


def main():
    board = [" "] * 9
    current_player = "X"
    winner = None

    while winner is None:
        print_board(board)
        player_move(board, current_player)
        winner = check_winner(board)
        current_player = "O" if current_player == "X" else "X"

    print_board(board)
    if winner == "draw":
        print("It's a draw!")
    else:
        print(f"Player {winner} wins!")


if __name__ == "__main__":
    main()
