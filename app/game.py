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

    def can_add_attack(self, card) -> bool:
        if not self.table:
            return False
        table_ranks = {pair[0].rank for pair in self.table}
        table_ranks |= {pair[1].rank for pair in self.table if pair[1] is not None}
        return card.rank in table_ranks

    def refill_hands(self):
        for idx in [self.attacker_index, self.defender_index]:
            player = self.players[idx]
            while len(player.hand) < 6 and len(self.deck) > 0:
                card = self.deck.draw()
                if card:
                    player.hand.append(card)

    def defender_takes(self):
        cards = [c for pair in self.table for c in pair if c is not None]
        self.defender.receive_cards(cards)
        self.table = []
        self.refill_hands()

    def round_complete(self):
        self.table = []
        self.attacker_index, self.defender_index = self.defender_index, self.attacker_index
        self.refill_hands()

    def check_winner(self):
        if len(self.deck) > 0:
            return None
        for player in self.players:
            if len(player.hand) == 0:
                return player
        return None

    def all_beaten(self) -> bool:
        return all(dfn is not None for _, dfn in self.table)

    def defend(self, attack_card, defense_card) -> bool:
        if not defense_card.beats(attack_card, self.trump_suit):
            return False
        self.defender.play_card(defense_card)
        for i, (atk, dfn) in enumerate(self.table):
            if atk == attack_card and dfn is None:
                self.table[i] = (atk, defense_card)
                break
        return True

    def add_attack(self, card) -> bool:
        if not self.can_add_attack(card):
            return False
        self.attacker.play_card(card)
        self.table.append((card, None))
        return True
