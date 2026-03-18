import json
from app.protocol import card_to_code, code_to_card, encode_state, encode_message, decode_message
from app.card import Card


def test_card_to_code():
    assert card_to_code(Card("7", "Hearts")) == "7H"
    assert card_to_code(Card("A", "Spades")) == "AS"

def test_code_to_card():
    card = code_to_card("7H")
    assert card.rank == "7"
    assert card.suit == "Hearts"

def test_encode_state():
    hand = [Card("7", "Hearts"), Card("A", "Spades")]
    table = [(Card("7", "Spades"), Card("J", "Spades"))]
    result = encode_state(hand, table, "Hearts", 20, 5, True, "attack")
    data = json.loads(result)
    assert data["type"] == "state"
    assert "7H" in data["hand"]
    assert data["trump"] == "Hearts"
    assert data["deck_count"] == 20
    assert data["your_turn"] is True
    assert data["phase"] == "attack"

def test_encode_message():
    result = encode_message("invalid", message="bad move")
    data = json.loads(result)
    assert data["type"] == "invalid"
    assert data["message"] == "bad move"

def test_decode_message():
    raw = '{"type": "play", "card": "7H"}'
    data = decode_message(raw)
    assert data["type"] == "play"
    assert data["card"] == "7H"
