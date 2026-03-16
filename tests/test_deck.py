from app.deck import Deck

def test_deck_exists():
    deck = Deck()
    assert deck

def test_deck_has_36_cards():
    assert len(Deck().cards) == 36

def test_deck_trump_suit():
    deck = Deck()
    assert deck.trump_suit == deck.cards[-1].suit
