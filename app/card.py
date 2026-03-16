# J - Валет, Q - Дама, K - Король, A - Туз
VALID_RANKS = {"6", "7", "8", "9", "10", "J", "Q", "K", "A"}
# Hearts - черви, Diamonds - буби, Clubs - крести, Spades - пики
VALID_SUITS = {"Hearts", "Diamonds", "Clubs", "Spades"}

SUIT_SYMBOLS = {"Hearts": "♥", "Diamonds": "♦", "Clubs": "♣", "Spades": "♠"}

RANK_ORDER = ["6", "7", "8", "9", "10", "J", "Q", "K", "A"]

class Card:
    def __init__(self, rank, suit):
        if rank not in VALID_RANKS or suit not in VALID_SUITS:
            raise ValueError("Invalid rank or suit")
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank}{SUIT_SYMBOLS[self.suit]}"

    @property
    def rank_index(self):
        return RANK_ORDER.index(self.rank)

    def __gt__(self, other):
        return self.rank_index > other.rank_index

    def __lt__(self, other):
        return self.rank_index < other.rank_index

    def __eq__(self, other):
        return self.rank == other.rank

    def beats(self, other: "Card", trump_suit: str) -> bool:
        if self.suit == other.suit:
            return self.rank_index > other.rank_index
        if self.suit == trump_suit:
            return True
        return False
