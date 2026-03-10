from app.card import Card

import pytest

def test_card_exists():
    card = Card()
    assert card != None
