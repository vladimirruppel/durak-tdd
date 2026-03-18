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
