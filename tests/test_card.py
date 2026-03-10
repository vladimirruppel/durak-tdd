from app.card import Card

import pytest

def test_card_exists():
    card = Card()
    assert card != None

# suits:
# Hearts - черви
# Diamonds - буби
# Clubs - крести
# Spades - пики
def test_card_has_suit():
    card = Card(suit="Hearts")
    assert card.suit == "Hearts"
