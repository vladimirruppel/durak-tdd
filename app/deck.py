import random
from app.card import Card, VALID_SUITS

RANKS = ["6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]

class Deck:
    def __init__(self):
        self.cards = [Card(rank, suit) for suit in SUITS for rank in RANKS]
        self.trump_suit = self.cards[-1].suit

    def shuffle(self):
        random.shuffle(self.cards)
        self.trump_suit = self.cards[-1].suit

    def deal(self, n: int) -> list:
        dealt = self.cards[:n]
        self.cards = self.cards[n:]
        return dealt
