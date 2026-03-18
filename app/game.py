from app.deck import Deck
from app.player import Player


class Game:
    def __init__(self, player1: Player, player2: Player):
        self.players = [player1, player2]
        self.deck = Deck()
        self.deck.shuffle()
        self.trump_suit = self.deck.trump_suit
        self.players[0].receive_cards(self.deck.deal(6))
        self.players[1].receive_cards(self.deck.deal(6))
