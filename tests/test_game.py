from app.game import Game
from app.player import Player
from app.card import Card as CardClass


def test_game_exists():
    p1 = Player("Alice")
    p2 = Player("Bob")
    game = Game(p1, p2)
    assert game
