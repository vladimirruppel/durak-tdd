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
        self.table = []
        self.attacker_index = self._determine_first_attacker()
        self.defender_index = 1 - self.attacker_index

    def _determine_first_attacker(self) -> int:
        best_index = 0
        best_rank = None
        for i, player in enumerate(self.players):
            trumps = [c for c in player.hand if c.suit == self.trump_suit]
            if trumps:
                min_trump = min(trumps, key=lambda c: c.rank_index)
                if best_rank is None or min_trump.rank_index < best_rank:
                    best_rank = min_trump.rank_index
                    best_index = i
        return best_index

    @property
    def attacker(self):
        return self.players[self.attacker_index]

    @property
    def defender(self):
        return self.players[self.defender_index]

    def attack(self, card) -> bool:
        self.attacker.play_card(card)
        self.table.append((card, None))
        return True
