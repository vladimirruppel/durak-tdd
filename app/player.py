class Player:
    def __init__(self, name: str):
        self.name = name
        self.hand = []

    def receive_cards(self, cards: list):
        self.hand.extend(cards)
