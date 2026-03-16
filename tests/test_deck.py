from app.deck import Deck

def test_deck_exists():
    deck = Deck()
    assert deck

def test_deck_has_36_cards():
    assert len(Deck().cards) == 36

def test_deck_trump_suit():
    deck = Deck()
    assert deck.trump_suit == deck.cards[-1].suit

def test_deck_shuffle():
    deck = Deck()
    original_order = [str(c) for c in deck.cards]
    deck.shuffle()
    shuffled_order = [str(c) for c in deck.cards]
    assert original_order != shuffled_order

def test_deck_deal():
    deck = Deck()
    dealt = deck.deal(6)
    assert len(dealt) == 6
    assert len(deck.cards) == 30

def test_deck_draw():
    deck = Deck()
    card = deck.draw()
    assert card is not None
    assert len(deck.cards) == 35

def test_deck_draw_empty():
    deck = Deck()
    deck.cards = []
    assert deck.draw() is None
