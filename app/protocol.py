import json
from app.card import Card

SUIT_CODES = {"Hearts": "H", "Diamonds": "D", "Clubs": "C", "Spades": "S"}
CODES_SUIT = {"H": "Hearts", "D": "Diamonds", "C": "Clubs", "S": "Spades"}


def card_to_code(card: Card) -> str:
    return f"{card.rank}{SUIT_CODES[card.suit]}"


def code_to_card(code: str) -> Card:
    suit_code = code[-1]
    rank = code[:-1]
    return Card(rank, CODES_SUIT[suit_code])


def encode_state(hand, table, trump_suit, deck_count, opponent_count, your_turn, phase, message="") -> str:
    return json.dumps({
        "type": "state",
        "hand": [card_to_code(c) for c in hand],
        "table": [{"attack": card_to_code(a), "defense": card_to_code(d) if d else None} for a, d in table],
        "trump": trump_suit,
        "deck_count": deck_count,
        "opponent_count": opponent_count,
        "your_turn": your_turn,
        "phase": phase,
        "message": message,
    })


def encode_message(msg_type: str, **kwargs) -> str:
    return json.dumps({"type": msg_type, **kwargs})


def decode_message(data: str) -> dict:
    return json.loads(data)
