class Player:
    def __init__(self, name: str):
        self.name = name
        self.hand = []

    def receive_cards(self, cards: list):
        self.hand.extend(cards)

    def play_card(self, card):
        for i, c in enumerate(self.hand):
            if c is card:
                del self.hand[i]
                return card
        raise ValueError("Card not in hand")
