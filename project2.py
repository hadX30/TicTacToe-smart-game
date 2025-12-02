import tkinter as tk
from tkinter import messagebox

class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")

        # Game variables
        self.board = {i: ' ' for i in range(1, 10)}  # 1..9 board using a dictionary
        self.buttons = {}
        self.game_running = False

        self.play_with = tk.StringVar(value="computer")  # "computer" or "player"
        self.player_letter = tk.StringVar(value="X")     # "X" or "O" for Player 1
        self.start_choice = tk.StringVar(value="yes")    # "yes" player starts, "no" computer starts

        self.current_turn = None      # "player1", "player2" or "computer"
        self.player1_symbol = "X"
        self.player2_symbol = "O"
        self.computer_symbol = "O"

        self.create_widgets()

    def create_widgets(self):
        top_frame = tk.Frame(self.root, padx=10, pady=10)
        top_frame.pack(side=tk.TOP, anchor="w")

        # "Play With" options
        play_with_label = tk.Label(top_frame, text="Play With")
        play_with_label.grid(row=0, column=0, sticky="w")

        tk.Radiobutton(top_frame, text="Computer",
                       variable=self.play_with, value="computer").grid(row=0, column=1, sticky="w")
        tk.Radiobutton(top_frame, text="Player 2",
                       variable=self.play_with, value="player").grid(row=0, column=2, sticky="w")

        # "Select" X / O
        select_label = tk.Label(top_frame, text="Select")
        select_label.grid(row=1, column=0, sticky="w")

        tk.Radiobutton(top_frame, text="X",
                       variable=self.player_letter, value="X").grid(row=1, column=1, sticky="w")
        tk.Radiobutton(top_frame, text="O",
                       variable=self.player_letter, value="O").grid(row=1, column=2, sticky="w")

        # "Start the game" Yes / No
        start_label = tk.Label(top_frame, text="Start the game")
        start_label.grid(row=2, column=0, sticky="w")

        tk.Radiobutton(top_frame, text="Yes",
                       variable=self.start_choice, value="yes").grid(row=2, column=1, sticky="w")
        tk.Radiobutton(top_frame, text="No",
                       variable=self.start_choice, value="no").grid(row=2, column=2, sticky="w")

        # Start button
        start_button = tk.Button(top_frame, text="start", width=10, command=self.start_game)
        start_button.grid(row=0, column=3, rowspan=3, padx=15)

        # Board frame
        board_frame = tk.Frame(self.root, padx=10, pady=10)
        board_frame.pack()

        # 3x3 board buttons
        idx = 1
        for r in range(3):
            for c in range(3):
                btn = tk.Button(board_frame, text="",
                                width=6, height=3,
                                command=lambda pos=idx: self.handle_click(pos))
                btn.grid(row=r, column=c, padx=2, pady=2)
                self.buttons[idx] = btn
                idx += 1

    # ---------- Game logic -----------

    def start_game(self):
        # Reset the board
        self.board = {i: ' ' for i in range(1, 10)}
        for i in self.buttons:
            self.buttons[i]["text"] = ""
            self.buttons[i]["state"] = tk.NORMAL

        self.game_running = True

        # Setup letters
        p1 = self.player_letter.get()
        p2 = "O" if p1 == "X" else "X"

        self.player1_symbol = p1
        self.player2_symbol = p2

        if self.play_with.get() == "computer":
            # Player vs Computer
            self.computer_symbol = p2
            if self.start_choice.get() == "yes":
                self.current_turn = "player1"
            else:
                self.current_turn = "computer"
                self.root.after(200, self.computer_move)
        else:
            # Player vs Player
            self.current_turn = "player1" if self.start_choice.get() == "yes" else "player2"

    def handle_click(self, position):
        if not self.game_running:
            return

        if self.board[position] != ' ':
            messagebox.showwarning("Invalid Move", "This position is already taken.")
            return

        if self.play_with.get() == "computer":
            if self.current_turn != "player1":
                return  # ignore clicks when it's computer's turn
            symbol = self.player1_symbol
            self.make_move(position, symbol)

            if not self.game_running:  # game ended
                return

            # Computer's turn
            self.current_turn = "computer"
            self.root.after(200, self.computer_move)
        else:
            # Player vs Player
            symbol = self.player1_symbol if self.current_turn == "player1" else self.player2_symbol
            self.make_move(position, symbol)

            if not self.game_running:
                return

            self.current_turn = "player2" if self.current_turn == "player1" else "player1"

    def make_move(self, position, symbol):
        self.board[position] = symbol
        self.buttons[position]["text"] = symbol

        if self.is_winner(symbol):
            if self.play_with.get() == "computer":
                if symbol == self.player1_symbol:
                    result = "You win!"
                else:
                    result = "Computer wins!"
            else:
                player = "Player 1" if symbol == self.player1_symbol else "Player 2"
                result = f"{player} wins!"

            self.end_game(result)
        elif self.is_draw():
            self.end_game("Game is a draw.")
        # else continue

    def computer_move(self):
        if not self.game_running:
            return

        move = self.get_best_move(self.board, self.computer_symbol, self.player1_symbol)

        if move is not None:
            self.make_move(move, self.computer_symbol)

        if self.game_running:  # if still running, give turn back to player
            self.current_turn = "player1"

    # ---------- AI (smart moves, unbeatable) -----------

    def get_best_move(self, board, computer_letter, player_letter):
        # Available moves
        available = [i for i in board if board[i] == ' ']

        # 1. Check if the computer can win in the next move
        for move in available:
            copy = board.copy()
            copy[move] = computer_letter
            if self.is_winner_for(copy, computer_letter):
                return move

        # 2. Block player's winning move
        for move in available:
            copy = board.copy()
            copy[move] = player_letter
            if self.is_winner_for(copy, player_letter):
                return move

        # 3. Take the center if available
        if 5 in available:
            return 5

        # 4. Take one of the corners
        corners = [1, 3, 7, 9]
        corner_moves = [c for c in corners if c in available]
        if corner_moves:
            return corner_moves[0]

        # 5. Take any side
        sides = [2, 4, 6, 8]
        side_moves = [s for s in sides if s in available]
        if side_moves:
            return side_moves[0]

        return None

    # ---------- Helpers -----------

    def is_winner(self, symbol):
        return self.is_winner_for(self.board, symbol)

    @staticmethod
    def is_winner_for(board, symbol):
        winning_combos = [
            (1, 2, 3),
            (4, 5, 6),
            (7, 8, 9),
            (1, 4, 7),
            (2, 5, 8),
            (3, 6, 9),
            (1, 5, 9),
            (3, 5, 7)
        ]
        for a, b, c in winning_combos:
            if board[a] == board[b] == board[c] == symbol:
                return True
        return False

    def is_draw(self):
        return all(self.board[i] != ' ' for i in self.board)

    def end_game(self, message):
        self.game_running = False
        # Disable board buttons
        for i in self.buttons:
            self.buttons[i]["state"] = tk.DISABLED

        messagebox.showinfo("Game Over", message)
        again = messagebox.askyesno("Play Again", "Do you want to start another game?")
        if again:
            # Re-enable buttons and restart with same settings
            for i in self.buttons:
                self.buttons[i]["state"] = tk.NORMAL
            self.start_game()

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()
