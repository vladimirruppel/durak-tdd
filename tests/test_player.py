import pytest
from app.player import Player
from app.card import Card


def test_player_exists():
    player = Player("Alice")
    assert player

def test_player_has_hand():
    assert Player("Alice").hand == []

def test_player_receive_cards():
    player = Player("Alice")
    cards = [Card("7", "Hearts"), Card("8", "Spades")]
    player.receive_cards(cards)
    assert len(player.hand) == 2

def test_player_play_card():
    player = Player("Alice")
    card = Card("7", "Hearts")
    player.receive_cards([card])
    played = player.play_card(card)
    assert played == card
    assert card not in player.hand

def test_player_play_invalid_card():
    player = Player("Alice")
    card = Card("7", "Hearts")
    with pytest.raises(ValueError):
        player.play_card(card)
