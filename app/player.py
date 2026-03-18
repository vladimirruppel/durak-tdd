class Player:
    def __init__(self, name: str):
        self.name = name
        self.hand = []

    def receive_cards(self, cards: list):
        self.hand.extend(cards)

    def play_card(self, card):
        if card not in self.hand:
            raise ValueError("Card not in hand")
        self.hand.remove(card)
        return card
