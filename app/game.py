from app.deck import Deck
from app.player import Player


class Game:
    def __init__(self, player1: Player, player2: Player):
        self.players = [player1, player2]
        self.deck = Deck()
        self.deck.shuffle()
