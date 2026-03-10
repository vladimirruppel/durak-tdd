VALID_SUITS = {"Hearts", "Diamonds", "Clubs", "Spades"}

class Card:
    def __init__(self, rank, suit):
        if suit not in VALID_SUITS:
            raise ValueError("Invalid suit name")
        self.rank = rank
        self.suit = suit
