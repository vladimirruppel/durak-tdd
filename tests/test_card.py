from app.card import Card

import pytest

def test_card_exists():
    card = Card(suit="Diamonds", rank="6")
    assert card

def test_card_has_suit():
    card = Card(suit="Hearts", rank="7")
    assert card.suit == "Hearts"

def test_card_wrong_suit():
    with pytest.raises(ValueError):
        Card(suit="InvalidSuit", rank="8")

def test_card_has_rank():
    card = Card(suit="Diamonds", rank="J")
    assert card.rank == "J"

def test_card_wrong_rank():
    with pytest.raises(ValueError):
        Card(suit="Diamonds", rank="1")

def test_card_str():
    assert str(Card("7", "Hearts")) == "7♥"
    assert str(Card("A", "Spades")) == "A♠"

def test_card_rank_order():
    ace = Card("A", "Hearts")
    six = Card("6", "Hearts")
    assert ace.rank_index > six.rank_index

def test_card_gt():
    assert Card("8", "Hearts") > Card("7", "Hearts")

def test_card_eq():
    assert Card("8", "Hearts") == Card("8", "Diamonds")

def test_card_beats_same_suit():
    assert Card("8", "Spades").beats(Card("7", "Spades"), "Hearts")

def test_card_trump_beats_non_trump():
    assert Card("6", "Hearts").beats(Card("A", "Spades"), "Hearts")

def test_card_non_trump_not_beats_trump():
    assert not Card("A", "Spades").beats(Card("6", "Hearts"), "Hearts")
