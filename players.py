from abc import ABC, abstractmethod
import random

class Player(ABC):
    def __init__(self, symbol):
        self.symbol = symbol
        self.__score = 0

    def add_win(self):
        self.__score += 1

    def get_score(self):
        return self.__score

    def reset_score(self):
        self.__score = 0

    @abstractmethod
    def chose_move(self, game_state, move=None):
        pass

class HumanPlayer(Player):
    def chose_move(self, game_state, move=None):
        r, c = move
        return (r, c) if game_state[r][c].cget('text') == '' else None

class BotPlayer(Player):
    def chose_move(self, game_state, move=None):
        empty_spots = [
            (r, c)
            for r in range(3)
            for c in range(3)
            if game_state[r][c].cget('text') == ''
        ]
        return random.choice(empty_spots) if empty_spots else None
