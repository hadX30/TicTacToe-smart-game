# Tic Tac Toe Game in Python

This project implements a **Tic Tac Toe** game in Python using **Tkinter** for the graphical user interface (GUI). The game allows the user to play against another player or the computer, with features that enhance gameplay, user experience, and code organization.

---

## Features

### **1. GUI Setup**
- The game starts with a **setup window** where the user can:
  1. Choose to play with the computer or another player.
  2. Choose their letter (X or O).
  3. Choose whether to start the game first or let the opponent start.

### **2. GUI-Based Gameplay**
- The game board is displayed as a **3x3 grid of buttons**.
- Players make moves by clicking the buttons on the board.
- The board updates dynamically, and buttons are disabled after being clicked.

### **3. Smart Computer Opponent**
- If the user chooses to play against the computer, the computer makes **smart moves**:
  1. **Winning Move**: The computer tries to win if possible.
  2. **Blocking Move**: The computer blocks the opponent's winning move.
  3. **Center Move**: The computer prioritizes the center position if no immediate win or block is possible.
  4. **Corner Move**: The computer selects one of the corners if the center is unavailable.
  5. **Random Move**: If no other options are better, the computer selects a random empty position.

### **4. Modular Game State Checks**
- The game logic is modularized into separate functions:
  1. `is_position_available(position)`: Checks if a position is empty.
  2. `check_winner(player)`: Checks if a player has met any winning conditions.
  3. `is_draw()`: Checks if the game has ended in a draw.

### **5. Tkinter Messages**
- **Alerts**:
  - If the user selects an unavailable position, a warning message is displayed.
- **Game Results**:
  - At the end of the game, a message box announces the winner or a draw.
- **Play Again Option**:
  - After the game ends, the user is asked if they want to play again.
  - If the user chooses "Yes," the game restarts.
  - If the user chooses "No," a goodbye message is displayed.

---

## How to Play

1. **Run the Game**:
   - Ensure you have Python installed on your system.
   - Run the `Tic_Tac_Toe.py` file:
     ```bash
     python Tic_Tac_Toe.py
     ```

2. **Setup the Game**:
   - Choose your opponent (computer or player).
   - Choose your letter (X or O).
   - Choose whether to start first.

3. **Play the Game**:
   - Click on the buttons to make your moves.
   - If playing against the computer, it will make its moves automatically.

4. **End of the Game**:
   - The game announces the winner or a draw.
   - Choose whether to play again or exit.

---

## Code Highlights:

### **Smart Computer Logic**
The computer uses the following strategy:
1. **Winning Move**: If the computer can win in the current turn, it makes the winning move.
2. **Blocking Move**: If the opponent is about to win, the computer blocks their move.
3. **Center Move**: If no immediate win or block is possible, the computer prioritizes the center position.
4. **Corner Move**: If the center is unavailable, the computer selects one of the corners.
5. **Random Move**: If no other options are better, the computer selects a random empty position.

### **Modular Game State Checks**
The following functions make the code cleaner and reusable:
- `is_position_available(position)`: Checks if a position is empty.
- `check_winner(player)`: Checks if a player has met any winning conditions.
- `is_draw()`: Checks if the game has ended in a draw.

### **Tkinter Messages**
- **Warning Messages**: Displayed for invalid moves.
- **Info Messages**: Displayed for game results (win or draw).
- **Yes/No Prompt**: Asks the user if they want to play again.

---

## Summary of Improvements
1. **User-Friendly GUI**: The game is entirely GUI-based, making it easy to play.
2. **Smart Computer**: The computer is a challenging opponent with strategic moves.
3. **Modular Code**: The game logic is organized into reusable functions.
4. **Enhanced User Interaction**: Alerts, results, and replay options improve the user experience.

---

Enjoy playing Tic Tac Toe!
