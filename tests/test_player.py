import pytest
from app.player import Player
from app.card import Card


def test_player_exists():
    player = Player("Alice")
    assert player
