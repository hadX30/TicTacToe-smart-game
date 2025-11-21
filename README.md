# Tic Tac Toe Game in Python

This project implements a **Tic Tac Toe** game in Python using **Tkinter** for the graphical user interface (GUI). The game allows the user to play against another player or the computer, with various features added step-by-step to enhance functionality, user experience, and code organization.

---

## Features Implemented

### **Feature 1: Basic GUI Setup**
- A simple GUI was created using **Tkinter** to allow the user to:
  1. Choose to play with the computer or another player.
  2. Choose their letter (X or O).
  3. Choose whether to start the game first or let the opponent start.
- The GUI collects these inputs and initializes the game accordingly.

**Purpose**: This replaced the text-based input system with a user-friendly graphical interface.

---

### **Feature 2: Using a Python Dictionary to Manage the Board**
- The game board was implemented as a **dictionary**, where:
  - Keys represent positions on the board (e.g., `'1,1'` for the top-left corner, `'3,3'` for the bottom-right corner).
  - Values represent the state of each position (`'X'`, `'O'`, or `' '` for empty).
- This replaced the previous nested list implementation.

**Benefits**:
- Simplifies board management.
- Makes it easier to reference positions programmatically (e.g., `'2,2'` for the center).

---

### **Feature 3: Smart Moves for the Computer**
- The computer's move logic was enhanced to make it "smart." The computer now:
  1. **Tries to win**: If the computer can win in the current turn, it makes the winning move.
  2. **Blocks the opponent**: If the opponent is about to win, the computer blocks their move.
  3. **Takes the center**: If no immediate win or block is possible, the computer prioritizes the center position (`'2,2'`).
  4. **Takes a corner**: If the center is unavailable, the computer takes one of the corners.
  5. **Makes a random move**: If no other options are available, the computer selects a random empty position.

**Difference Between Computer Before and After Being Smart**:
- **Before**: The computer made random moves, which made it easy to beat.
- **After**: The computer uses a strategic approach, making it challenging to beat and ensuring it never loses.

---

### **Feature 4: Modular Game State Checks**
- The logic for checking the game state was modularized into separate functions:
  1. `is_position_available(position)`: Checks if a position is empty.
  2. `check_winner(player)`: Checks if a player has met any winning conditions.
  3. `is_draw()`: Checks if the game has ended in a draw (all positions are filled).

**How This Organized the Code**:
- **Before**: The logic for these checks was scattered throughout the code, making it harder to read and maintain.
- **After**: These checks were moved into dedicated functions, improving:
  - **Readability**: The game logic is now easier to follow.
  - **Reusability**: The same functions can be used in multiple places (e.g., for both the computer and the player).
  - **Maintainability**: Any changes to the logic (e.g., adding new winning conditions) can be made in one place.

---

### **Feature 5: Tkinter Messages for Alerts and Results**
- **Tkinter message boxes** were added to improve user interaction:
  1. **Invalid Move Alerts**: If the user selects an unavailable position, a warning message is displayed.
  2. **Game Results**: At the end of the game, a message box announces the winner or a draw.
  3. **Play Again Option**: After the game ends, the user is asked if they want to play again. If they choose "Yes," the game restarts; otherwise, a goodbye message is displayed.

**Purpose**: This feature enhances the user experience by providing clear feedback and options at every stage of the game.

---

## Summary of Improvements
1. **User-Friendly GUI**: Replaced text-based input with a graphical interface.
2. **Dictionary-Based Board**: Simplified board management and improved code clarity.
3. **Smart Computer**: Made the computer a challenging opponent with strategic moves.
4. **Modular Code**: Organized game state checks into reusable functions.
5. **Enhanced User Interaction**: Added message boxes for alerts, results, and replay options.

---

## How to Run the Game
1. Ensure you have Python installed on your system.
2. Run the `Tic_Tac_Toe.py` file:
   ```bash
   python Tic_Tac_Toe.py
