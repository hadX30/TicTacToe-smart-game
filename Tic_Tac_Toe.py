# Implementing a simple Tic Tac Toe game in Python.
import tkinter as tk
from tkinter import messagebox
import random

def TicTacToe():
    # Define variables in the enclosing scope
    current_player = None
    board = None
    play_with_computer = None
    user_letter = None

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

        # Initialize the board and game variables
        play_with_computer = (opponent == 'computer')
        current_player = user_letter if start_first == 'yes' else ('O' if user_letter == 'X' else 'X')
        board = {f"{row},{col}": ' ' for row in range(1, 4) for col in range(1, 4)}

        # Close the setup window and start the game
        root.destroy()
        display_board()

    def display_board():
        nonlocal current_player, board, play_with_computer, user_letter

        # Create a new window for the game board
        game_window = tk.Tk()
        game_window.title("Tic Tac Toe")

        # Function to handle a move
        def handle_move(row, col):
            nonlocal current_player

            position = f"{row},{col}"
            if not is_position_available(position):
                messagebox.showwarning("Invalid Move", "This position is already taken!")
                return

            # Update the board and button text
            board[position] = current_player
            buttons[position].config(text=current_player, state="disabled")

            # Check for a winner or a draw
            if check_winner(current_player):
                messagebox.showinfo("Game Over", f"Player {current_player} wins!")
                ask_to_play_again(game_window)
                return
            if is_draw():
                messagebox.showinfo("Game Over", "It's a draw!")
                ask_to_play_again(game_window)
                return

            # Switch players
            current_player = 'O' if current_player == 'X' else 'X'

            # If playing with the computer, let it make a move
            if play_with_computer and current_player != user_letter:
                computer_move()

        def computer_move():
            nonlocal current_player

            # Smart move logic for the computer
            for position in board:
                if board[position] == ' ':
                    board[position] = current_player
                    if check_winner(current_player):
                        row, col = map(int, position.split(','))
                        return handle_move(row, col)
                    board[position] = ' '  # Undo the move

            opponent = 'O' if current_player == 'X' else 'X'
            for position in board:
                if board[position] == ' ':
                    board[position] = opponent
                    if check_winner(opponent):
                        board[position] = ' '  # Undo the move
                        row, col = map(int, position.split(','))
                        return handle_move(row, col)
                    board[position] = ' '  # Undo the move

            if board['2,2'] == ' ':
                return handle_move(2, 2)

            for corner in ['1,1', '1,3', '3,1', '3,3']:
                if board[corner] == ' ':
                    row, col = map(int, corner.split(','))
                    return handle_move(row, col)

            for position in board:
                if board[position] == ' ':
                    row, col = map(int, position.split(','))
                    return handle_move(row, col)

        # Create the game board buttons
        buttons = {}
        for row in range(1, 4):
            for col in range(1, 4):
                position = f"{row},{col}"
                button = tk.Button(game_window, text=" ", font=("Arial", 24), width=5, height=2,
                                   command=lambda r=row, c=col: handle_move(r, c))
                button.grid(row=row, column=col)
                buttons[position] = button

        game_window.mainloop()

    # Function to check if a position is available
    def is_position_available(position):
        return board[position] == ' '

    # Function to check if a player has won
    def check_winner(player):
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

    # Function to check if the game is a draw
    def is_draw():
        return all(value != ' ' for value in board.values())

    # Function to ask the user if they want to play again
    def ask_to_play_again(game_window):
        game_window.destroy()
        play_again = messagebox.askyesno("Play Again", "Do you want to start a new game?")
        if play_again:
            TicTacToe()
        else:
            messagebox.showinfo("Goodbye", "Thanks for playing!")

    # Initialize the Tkinter window for setup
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
