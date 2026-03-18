from app.game import Game
from app.player import Player
from app.card import Card as CardClass


def test_game_exists():
    p1 = Player("Alice")
    p2 = Player("Bob")
    game = Game(p1, p2)
    assert game

def test_game_trump_suit():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    assert game.trump_suit == game.deck.trump_suit

def test_game_initial_deal():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    assert len(p1.hand) == 6
    assert len(p2.hand) == 6
    assert len(game.deck) == 24

def test_game_round_complete():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    old_attacker = game.attacker_index
    old_defender = game.defender_index
    game.table = [(CardClass("7", "Spades"), CardClass("8", "Spades"))]
    game.round_complete()
    assert len(game.table) == 0
    assert game.attacker_index == old_defender
    assert game.defender_index == old_attacker

def test_game_refill_hands():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    game.attacker.hand = game.attacker.hand[:2]
    game.defender.hand = game.defender.hand[:2]
    game.refill_hands()
    assert len(game.attacker.hand) == 6
    assert len(game.defender.hand) == 6

def test_game_check_winner():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    assert game.check_winner() is None
    game.deck.cards = []
    game.attacker.hand = []
    winner = game.check_winner()
    assert winner == game.attacker

def test_game_defender_takes():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    c1, c2 = CardClass("7", "Spades"), CardClass("8", "Spades")
    game.table = [(c1, None), (c2, None)]
    defender = game.defender
    initial_hand_size = len(defender.hand)
    old_attacker = game.attacker_index
    game.defender_takes()
    assert len(game.table) == 0
    assert len(defender.hand) >= initial_hand_size + 2
    assert game.attacker_index == old_attacker

def test_game_all_beaten():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    game.table = [(CardClass("7", "Spades"), CardClass("8", "Spades"))]
    assert game.all_beaten() is True
    game.table = [(CardClass("7", "Spades"), None)]
    assert game.all_beaten() is False

def test_game_defend_valid():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    attack_card = CardClass("7", "Spades")
    defend_card = CardClass("8", "Spades")
    game.table = [(attack_card, None)]
    game.players[game.defender_index].hand = [defend_card]
    result = game.defend(attack_card, defend_card)
    assert result is True
    assert defend_card not in game.defender.hand
    assert game.table[0][1] == defend_card

def test_game_defend_invalid():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    attack_card = CardClass("8", "Spades")
    defend_card = CardClass("7", "Spades")
    game.table = [(attack_card, None)]
    game.players[game.defender_index].hand = [defend_card]
    result = game.defend(attack_card, defend_card)
    assert result is False
    assert defend_card in game.defender.hand

def test_game_add_attack_valid():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    first_card = game.attacker.hand[0]
    game.attack(first_card)
    same_rank = None
    for c in game.attacker.hand:
        if c.rank == first_card.rank:
            same_rank = c
            break
    if same_rank:
        result = game.add_attack(same_rank)
        assert result is True

def test_game_add_attack_invalid_rank():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    first_card = game.attacker.hand[0]
    game.attack(first_card)
    different = None
    for c in game.attacker.hand:
        if c.rank != first_card.rank:
            different = c
            break
    if different:
        assert game.add_attack(different) is False

def test_game_attack():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    attacker = game.attacker
    card = attacker.hand[0]
    game.attack(card)
    assert not any(c is card for c in attacker.hand)
    assert len(game.table) == 1
    assert game.table[0][0] is card

def test_game_first_attacker_has_lowest_trump():
    p1, p2 = Player("Alice"), Player("Bob")
    game = Game(p1, p2)
    attacker = game.players[game.attacker_index]
    trump_cards = [c for c in attacker.hand if c.suit == game.trump_suit]
    if trump_cards:
        min_trump = min(trump_cards, key=lambda c: c.rank_index)
        all_trumps = [c for p in game.players for c in p.hand if c.suit == game.trump_suit]
        assert min_trump.rank_index == min(c.rank_index for c in all_trumps)
