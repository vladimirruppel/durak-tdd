VALID_SUITS = {"Hearts", "Diamonds", "Clubs", "Spades"}

class Card:
    def __init__(self, suit):
        if suit not in VALID_SUITS:
            raise ValueError("Invalid suit name")
        self.suit = suit
