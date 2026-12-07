# comp120_assignment3
COMP120_versioncontrol
## Game Title
Tic-Tac-Toe

## Group Members
- Anthony Lue
- Joshua Pavusthy
- Hektor Schena

## Game Description
Tic-Tac-Toe is a game developed using Python and Tkinter. 
The game consists of a 3x3 board where a human player and a bot take turns placing O or X in an available space.

## Game Objective
The objective is to place three matching symbols in a horizontal, vertical, or diagonal line before the opponent.

## Game Rules
1. The bot (X) starts the game.
2. The human player (O) and bot (X) take turns.
3. An occupied space cannot be selected again.
4. A player wins by placing three matching symbols in a row, column, or diagonal.
5. If all nine spaces are filled without a winner, the bot receives a point.
6. The board automatically resets after each completed round.

## Game Controls
- Use the mouse to select an available square on the game board.
- Click the Reset Scores button to reset both scores and the total rounds played.

## Python Libraries
- tkinter: Creates the graphical user interface.
- abc: Implements abstract classes and methods.
- random: Allows the computer to select an available move.

## GitHub Repository
https://github.com/Hektor-Schena/comp120_assignment3

## Instructions for Running the Game
1. Install Python on your computer.
2. Ensure Tkinter is installed and available.
3. Clone or download the GitHub repository.
4. Open the project folder in Visual Studio Code.
5. Open the tic-tac-toe.py file.
6. Run the Python program.
7. Use the mouse to play Tic-Tac-Toe.

## Classes and Responsibilities
- Player: Abstract parent class that stores the player's symbol and score.
- HumanPlayer: Allows a human player to select an available square.
- BotPlayer: Allows the computer to randomly select an available square.

## Object-Oriented Programming Principles

### Encapsulation
The Player class protects the score using the private attribute `__score`. The
`add_win()`, `get_score()`, and `reset_score()` methods control access and changes to the score.

### Inheritance
The HumanPlayer and BotPlayer classes inherit from the Player parent class.

### Polymorphism
The HumanPlayer and BotPlayer classes implement the chose_move() method differently.

### Abstraction
The Player class uses ABC and @abstractmethod to define the required chose_move() method.

### Individual Group Contributions
Anthony Lue: Developed the core game loop, event handling, and user interface controls.

Joshua Pavusthy: Worked on the README documentation and added finishing touches, including colour differentiation, 
turn indicators, highlighting winning squares, a Reset Scores button, and a total rounds played counter.

Hektor Schena: Designed the OOP class architecture and handled the integration between classes and the game logic.

### Future Improvements
Improve the bot's decision-making strategy instead of selecting squares randomly.
