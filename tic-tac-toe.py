from tkinter import *
from tkinter import messagebox
from players import HumanPlayer, BotPlayer

def end_round(winner, message):
    global current_player
    winner.add_win()
    score_label.config(text=f"Player (O): {human.get_score()}   |   Bot (X): {bot.get_score()}")
    messagebox.showinfo("Game Over", message)
    for row in board:
        for btn in row:
            btn.configure(text='')
    current_player = bot
    root.after(100, bot_turn)

def check_game_end():
    temp = []
    win = False
    who = ''
    for i in board:
        for g in i:
            temp.append(g.cget('text'))
    for i in range(0, 8, 1):
        if i in (0, 1, 2):
            if temp[i] == temp[i + 3] and temp[i] == temp[i + 6] and (temp[i], temp[i + 3], temp[i + 6]).count('') != 3:
                win, who = True, temp[i]
                break
        if i in (0, 3, 6):
            if temp[i] == temp[i + 1] and temp[i] == temp[i + 2] and (temp[i], temp[i + 1], temp[i + 2]).count('') != 3:
                win, who = True, temp[i]
                break
        if i == 0:
            if temp[0] == temp[4] and temp[0] == temp[8] and (temp[0], temp[4], temp[8]).count('') != 3:
                win, who = True, temp[0]
                break
        if i == 2:
            if temp[i] == temp[4] and temp[i] == temp[6] and (temp[i], temp[4], temp[6]).count('') != 3:
                win, who = True, temp[i]
                break
    if win:
        if who == human.symbol:
            end_round(human, "You win!")
        else:
            end_round(bot, "Bot wins!")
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
        board[r][c].configure(text=bot.symbol)
        if not check_game_end():
            current_player = human

def callback(r, c):
    global current_player
    if current_player != human:
        return
    chosen = human.chose_move(board, (r, c))
    if chosen:
        board[r][c].configure(text=human.symbol)
        if not check_game_end():
            current_player = bot
            root.after(100, bot_turn)


root = Tk()
root.title("Tic-Tac-Toe")

bot = BotPlayer('X')
human = HumanPlayer('O')
current_player = bot

score_label = Label(root, text="Player (O): 0   |   Bot (X): 0", font=('Verdana', 14, 'bold'))
score_label.grid(row=0, column=0, columnspan=3, pady=10)

board = [
    [Button(root, font=('Verdana', 56), width=3, bg='yellow', command=lambda r=i, c=j: callback(r, c))
    for j in range(3)]
    for i in range(3)
]
for i in range(3):
    for j in range(3):
        board[i][j].grid(row=i + 1, column=j)

root.after(100, bot_turn)
root.mainloop()
