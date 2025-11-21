# Implementing a simple Tic Tac Toe game in Python
import os
import platform
import random
import tkinter as tk
from tkinter import messagebox

# define the Tic Tac Toe game function
def TicTacToe():
    # Define variables in the enclosing scope
    current_player = None
    board = None
    play_with_computer = None
    user_letter = None  # Define user_letter in the enclosing scope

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
        nonlocal current_player, board, play_with_computer

        def print_board():
            # Display the board in the console (for debugging)
            for row in range(1, 4):
                print(" | ".join(board[f"{row},{col}"] for col in range(1, 4)))
                if row < 3:
                    print("--+---+--")
            print()

        def is_position_available(position):
            # Check if the selected position is available
            return board[position] == ' '

        def check_winner(player):
            # Check all possible winning conditions
            win_conditions = [
                # Rows
                [f"1,{col}" for col in range(1, 4)],
                [f"2,{col}" for col in range(1, 4)],
                [f"3,{col}" for col in range(1, 4)],
                # Columns
                [f"{row},1" for row in range(1, 4)],
                [f"{row},2" for row in range(1, 4)],
                [f"{row},3" for row in range(1, 4)],
                # Diagonals
                ["1,1", "2,2", "3,3"],
                ["1,3", "2,2", "3,1"]
            ]
            for condition in win_conditions:
                if all(board[pos] == player for pos in condition):
                    return True
            return False

        def is_draw():
            # Check if all positions are filled
            return all(value != ' ' for value in board.values())

        def computer_move():
            # Smart move logic for the computer
            for position in board:
                if board[position] == ' ':
                    board[position] = current_player
                    if check_winner(current_player):
                        return position
                    board[position] = ' '  # Undo the move

            opponent = 'O' if current_player == 'X' else 'X'
            for position in board:
                if board[position] == ' ':
                    board[position] = opponent
                    if check_winner(opponent):
                        board[position] = ' '  # Undo the move
                        return position
                    board[position] = ' '  # Undo the move

            if board['2,2'] == ' ':
                return '2,2'

            for corner in ['1,1', '1,3', '3,1', '3,3']:
                if board[corner] == ' ':
                    return corner

            for position in board:
                if board[position] == ' ':
                    return position

            return None

        print_board()
        while True:
            if play_with_computer and current_player != user_letter:
                # Computer's turn
                move = computer_move()
                if move:
                    board[move] = current_player
                    print(f"Computer chose: {move}")
            else:
                # Human player's turn
                move = input(f"Player {current_player}, enter your move (row,col): ")
                if move not in board or not is_position_available(move):
                    messagebox.showwarning("Invalid Move", "This position is not available. Try again.")
                    continue
                board[move] = current_player

            print_board()

            # Check for a winner or a draw
            if check_winner(current_player):
                messagebox.showinfo("Game Over", f"Player {current_player} wins!")
                break
            if is_draw():
                messagebox.showinfo("Game Over", "It's a draw!")
                break

            # Switch players
            current_player = 'O' if current_player == 'X' else 'X'

        # Ask the user if they want to play again
        play_again = messagebox.askyesno("Play Again", "Do you want to start a new game?")
        if play_again:
            TicTacToe()  # Restart the game
        else:
            messagebox.showinfo("Goodbye", "Thanks for playing!")

    def start_game():
        nonlocal current_player, board, play_with_computer, user_letter

        # Get user choices
        opponent = opponent_var.get()
        user_letter = letter_var.get()
        start_first = start_var.get()

        if not opponent:
            messagebox.showerror("Error", "Please choose an opponent!")
            return
        if not user_letter:
            messagebox.showerror("Error", "Please choose your letter (X or O)!")
            return
        if not start_first:
            messagebox.showerror("Error", "Please choose who starts first!")
            return

        # Display user choices
        messagebox.showinfo("Game Setup", f"You chose to play with: {opponent}\n"
                                          f"Your letter: {user_letter}\n"
                                          f"You {'start first' if start_first == 'yes' else 'let the opponent start first'}.")

        # Initialize the board and game variables
        play_with_computer = (opponent == 'computer')
        current_player = user_letter if start_first == 'yes' else ('O' if user_letter == 'X' else 'X')
        board = {f"{row},{col}": ' ' for row in range(1, 4) for col in range(1, 4)}

        # Proceed to the game
        root.destroy()  # Close the setup window to start the game
        play_game()

    # Initialize the Tkinter window
    root = tk.Tk()
    root.title("Tic Tac Toe Setup")

    # Variables to store user choices
    opponent_var = tk.StringVar()
    letter_var = tk.StringVar()
    start_var = tk.StringVar()

    # Opponent selection
    tk.Label(root, text="Choose your opponent:").pack(anchor="w")
    tk.Radiobutton(root, text="Computer", variable=opponent_var, value="computer").pack(anchor="w")
    tk.Radiobutton(root, text="Player", variable=opponent_var, value="player").pack(anchor="w")

    # Letter selection
    tk.Label(root, text="Choose your letter:").pack(anchor="w")
    tk.Radiobutton(root, text="X", variable=letter_var, value="X").pack(anchor="w")
    tk.Radiobutton(root, text="O", variable=letter_var, value="O").pack(anchor="w")

    # Starting player selection
    tk.Label(root, text="Do you want to start first?").pack(anchor="w")
    tk.Radiobutton(root, text="Yes", variable=start_var, value="yes").pack(anchor="w")
    tk.Radiobutton(root, text="No", variable=start_var, value="no").pack(anchor="w")

    # Start button
    tk.Button(root, text="Start Game", command=start_game).pack(pady=10)

    # Run the Tkinter event loop
    root.mainloop()

# Run the game
TicTacToe()
