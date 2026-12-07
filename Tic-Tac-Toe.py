from tkinter import *
from tkinter import messagebox
from players import HumanPlayer, BotPlayer

def reset_scores():
    human.reset_score()
    bot.reset_score()
    score_label.config(text="Player (O): 0 | Bot (X): 0")
    rounds_label.config(text="Total rounds played: 0")

def end_round(winner, message, winning_cells=None):
    global current_player
    winner.add_win()
    score_label.config(text=f"Player (O): {human.get_score()}   |   Bot (X): {bot.get_score()}")
    total_rounds = human.get_score() + bot.get_score()
    rounds_label.config(text=f"Total rounds played: {total_rounds}")
    if winning_cells:
        for r, c in winning_cells:
            board[r][c].configure(bg='lightgreen')
    messagebox.showinfo("Game Over", message)
    for row in board:
        for btn in row:
            btn.configure(text='', bg='yellow')
    current_player = bot
    turn_label.config(text="Bot's turn (X)")
    root.after(1000, bot_turn)

def check_game_end():
    temp = []
    win = False
    who = ''
    winning_cells = []
    for i in board:
        for g in i:
            temp.append(g.cget('text'))
    for i in range(0, 8, 1):
        if i in (0, 1, 2):
            if temp[i] == temp[i + 3] and temp[i] == temp[i + 6] and (temp[i], temp[i + 3], temp[i + 6]).count('') != 3:
                win, who = True, temp[i]
                winning_cells = [(0, i), (1, i), (2, i)]
                break
        if i in (0, 3, 6):
            if temp[i] == temp[i + 1] and temp[i] == temp[i + 2] and (temp[i], temp[i + 1], temp[i + 2]).count('') != 3:
                win, who = True, temp[i]
                winning_cells = [(i // 3, 0), (i // 3, 1), (i // 3, 2)]
                break
        if i == 0:
            if temp[0] == temp[4] and temp[0] == temp[8] and (temp[0], temp[4], temp[8]).count('') != 3:
                win, who = True, temp[0]
                winning_cells = [(0, 0), (1, 1), (2, 2)]
                break
        if i == 2:
            if temp[i] == temp[4] and temp[i] == temp[6] and (temp[i], temp[4], temp[6]).count('') != 3:
                win, who = True, temp[i]
                winning_cells = [(0, 2), (1, 1), (2, 0)]
                break
    if win:
        if who == human.symbol:
            end_round(human, "You win!", winning_cells)
        else:
            end_round(bot, "Bot wins!", winning_cells)
        return True
    if '' not in temp:
        end_round(bot, "It's a draw! Bot wins!")
        return True
    return False


def bot_turn():
    global current_player
    chosen = bot.chose_move(board)
    if chosen:
        r, c = chosen
        board[r][c].configure(text=bot.symbol, fg='red')
        if not check_game_end():
            current_player = human
            turn_label.config(text="Your turn (O)")

def callback(r, c):
    global current_player
    if current_player != human:
        return
    chosen = human.chose_move(board, (r, c))
    if chosen:
        board[r][c].configure(text=human.symbol, fg='blue')
        if not check_game_end():
            current_player = bot
            turn_label.config(text="Bot's turn (X)")
            root.after(1000, bot_turn)


root = Tk()
root.title("Tic-Tac-Toe")

bot = BotPlayer('X')
human = HumanPlayer('O')
current_player = bot

score_label = Label(root, text="Player (O): 0   |   Bot (X): 0", font=('Verdana', 14, 'bold'))
score_label.grid(row=0, column=0, columnspan=3, pady=10)
turn_label = Label(root, text="Bot's turn (X)", font=('Verdana', 12))
turn_label.grid(row=4, column=0, columnspan=3, pady=10)

reset_button = Button(root, text="Reset Scores", command=reset_scores)
reset_button.grid(row=5, column=0, columnspan=3, pady=10)

rounds_label = Label(root, text="Total rounds played: 0", font=('Verdana', 12))
rounds_label.grid(row=6, column=0, columnspan=3, pady=10)

board = [
    [Button(root, font=('Verdana', 56), width=3, bg='yellow', command=lambda r=i, c=j: callback(r, c))
    for j in range(3)]
    for i in range(3)
]
for i in range(3):
    for j in range(3):
        board[i][j].grid(row=i + 1, column=j)

root.after(1000, bot_turn)
root.mainloop()
