import json
from app.protocol import card_to_code, code_to_card, encode_state, encode_message, decode_message
from app.card import Card


def test_card_to_code():
    assert card_to_code(Card("7", "Hearts")) == "7H"
    assert card_to_code(Card("A", "Spades")) == "AS"
