# Implementing a simple Tic Tac Toe game in Python
import os
import platform
import random

# define the Tic Tac Toe game function
def TicTacToe():
    def clear_screen():
        os.system('cls' if platform.system() == 'Windows' else 'clear')

    def print_board():
        clear_screen()
        for row in board:
            print(" | ".join(row))
            print("--+---+--")
        print()

    def check_winner(player):
        win_conditions = [
            # Rows
            [(0, 0), (0, 1), (0, 2)],
            [(1, 0), (1, 1), (1, 2)],
            [(2, 0), (2, 1), (2, 2)],
            # Columns
            [(0, 0), (1, 0), (2, 0)],
            [(0, 1), (1, 1), (2, 1)],
            [(0, 2), (1, 2), (2, 2)],
            # Diagonals
            [(0, 0), (1, 1), (2, 2)],
            [(0, 2), (1, 1), (2, 0)]
        ]
        for condition in win_conditions:
            if all(board[x][y] == player for x, y in condition):
                return True
        return False

    def is_draw():
        return all(cell != ' ' for row in board for cell in row)

    def is_position_available(row, col):
        return board[row][col] == ' '

    def player_move(player):
        if play_with_computer and player != user_letter:
            # Computer makes a move
            while True:
                row, col = random.randint(0, 2), random.randint(0, 2)
                if is_position_available(row, col):
                    board[row][col] = player
                    break
        else:
            # Human player makes a move
            while True:
                try:
                    print("Guide: Enter your move as 'row,col' (e.g., 1,2 for row 1, column 2).")
                    move = input(f"Player {player}, enter your move (row,col): ")
                    row, col = map(int, move.split(','))
                    row -= 1
                    col -= 1
                    if row < 0 or row > 2 or col < 0 or col > 2 or not is_position_available(row, col):
                        print("Invalid move. Try again.")
                    else:
                        board[row][col] = player
                        break
                except (ValueError, IndexError):
                    print("Invalid input. Please enter your move as 'row,col' (e.g., 1,2).")

    def play_game():
        nonlocal current_player
        print_board()
        while True:
            player_move(current_player)
            print_board()
            if check_winner(current_player):
                print(f"Player {current_player} wins!")
                return
            if is_draw():
                print("It's a draw!")
                return
            current_player = 'O' if current_player == 'X' else 'X'

    while True:
        # Game setup
        print("Welcome to Tic Tac Toe!")
        opponent = input("Do you want to play with 'computer' or 'player'? ").strip().lower()
        while opponent not in ['computer', 'player']:
            opponent = input("Invalid choice. Please choose 'computer' or 'player': ").strip().lower()

        play_with_computer = (opponent == 'computer')

        user_letter = input("Choose your letter (X or O): ").strip().upper()
        while user_letter not in ['X', 'O']:
            user_letter = input("Invalid choice. Please choose X or O: ").strip().upper()

        current_player = user_letter if input("Do you want to start first? (yes/no): ").strip().lower() == 'yes' else ('O' if user_letter == 'X' else 'X')

        # Initialize the board
        board = [[' ' for _ in range(3)] for _ in range(3)]

        # Play the game
        play_game()

        # Ask if the user wants to play again
        if input("Do you want to play again? (yes/no): ").strip().lower() != 'yes':
            print("Thanks for playing!")
            break

# Run the game
TicTacToe()


#------------------------------------------------------------- the function that impelements algorithm for smart movements -------------------------------------------
"""
    def smart_move(player):
        opponent = 'O' if player == 'X' else 'X'
        EMPTY = ' '

        def wins_if_play(r, c, p):
            board[r][c] = p
            w = check_winner(p)
            board[r][c] = EMPTY
            return w

        def is_fork_move(r, c, p):
            board[r][c] = p
            wins = 0
            for rr in range(3):
                for cc in range(3):
                    if board[rr][cc] == EMPTY and wins_if_play(rr, cc, p):
                        wins += 1
            board[r][c] = EMPTY
            return wins >= 2

        # 1) Win now
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY and wins_if_play(r, c, player):
                    board[r][c] = player
                    return

        # 2) Block opponent win
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY and wins_if_play(r, c, opponent):
                    board[r][c] = player
                    return

        # 3) Create a fork
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY and is_fork_move(r, c, player):
                    board[r][c] = player
                    return

        # 4) Block opponent fork
        fork_blocks = []
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY and is_fork_move(r, c, opponent):
                    fork_blocks.append((r, c))
        if fork_blocks:
            r, c = fork_blocks[0]
            board[r][c] = player
            return

        # 5) Center
        if board[1][1] == EMPTY:
            board[1][1] = player
            return

        # 6) Opposite corner
        corners = [(0,0), (0,2), (2,0), (2,2)]
        opposite = {(0,0):(2,2), (2,2):(0,0), (0,2):(2,0), (2,0):(0,2)}
        for (r, c) in corners:
            rr, cc = opposite[(r, c)]
            if board[r][c] == opponent and board[rr][cc] == EMPTY:
                board[rr][cc] = player
                return

        # 7) Any corner
        for (r, c) in corners:
            if board[r][c] == EMPTY:
                board[r][c] = player
                return

        # 8) Any side
        for (r, c) in [(0,1), (1,0), (1,2), (2,1)]:
            if board[r][c] == EMPTY:
                board[r][c] = player
                return
    """
