VALID_RANKS = {"6", "7", "8", "9", "10", "J", "Q", "K", "A"}
VALID_SUITS = {"Hearts", "Diamonds", "Clubs", "Spades"}

class Card:
    def __init__(self, rank, suit):
        if rank not in VALID_RANKS or suit not in VALID_SUITS:
            raise ValueError("Invalid rank or suit")
        self.rank = rank
        self.suit = suit
