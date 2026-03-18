import json
import socket
import threading
import time
from app.server import GameServer
from app.player import Player
from app.game import Game
from app.protocol import card_to_code


def test_server_start():
    server = GameServer("localhost", 15801)
    t = threading.Thread(target=server.start)
    t.daemon = True
    t.start()
    time.sleep(0.1)
    assert server.running is True
    server.stop()


def test_server_accept_connections():
    server = GameServer("localhost", 15802)
    def run():
        server.start()
        server.accept_players()
    t = threading.Thread(target=run)
    t.daemon = True
    t.start()
    time.sleep(0.1)
    c1 = socket.socket()
    c1.connect(("localhost", 15802))
    c2 = socket.socket()
    c2.connect(("localhost", 15802))
    time.sleep(0.2)
    assert len(server.connections) == 2
    c1.close()
    c2.close()
    server.stop()


def test_server_send_recv():
    server = GameServer("localhost", 15803)
    def run():
        server.start()
        server.accept_players()
        server.send_to(0, '{"type":"test"}')
    t = threading.Thread(target=run)
    t.daemon = True
    t.start()
    time.sleep(0.1)
    c1 = socket.socket()
    c1.connect(("localhost", 15803))
    c2 = socket.socket()
    c2.connect(("localhost", 15803))
    time.sleep(0.2)
    c1.settimeout(1.0)
    data = b""
    while b"\n" not in data:
        data += c1.recv(1024)
    assert b'"type"' in data
    c1.close()
    c2.close()
    server.stop()


def test_server_broadcast_state():
    server = GameServer("localhost", 15804)
    def run():
        server.start()
        server.accept_players()
        p1 = Player("P1")
        p2 = Player("P2")
        server.game = Game(p1, p2)
        server.broadcast_state()
    t = threading.Thread(target=run)
    t.daemon = True
    t.start()
    time.sleep(0.1)
    c1 = socket.socket()
    c1.connect(("localhost", 15804))
    c2 = socket.socket()
    c2.connect(("localhost", 15804))
    time.sleep(0.3)
    for c in [c1, c2]:
        c.settimeout(1.0)
        data = b""
        try:
            while b"\n" not in data:
                data += c.recv(1024)
        except Exception:
            pass
        assert b'"state"' in data
    c1.close()
    c2.close()
    server.stop()


def test_server_handle_valid_move():
    server = GameServer("localhost", 15805)
    def run():
        server.start()
        server.accept_players()
        p1 = Player("P1")
        p2 = Player("P2")
        server.game = Game(p1, p2)
    t = threading.Thread(target=run)
    t.daemon = True
    t.start()
    time.sleep(0.1)
    c1 = socket.socket()
    c1.connect(("localhost", 15805))
    c2 = socket.socket()
    c2.connect(("localhost", 15805))
    time.sleep(0.3)
    attacker_idx = server.game.attacker_index
    card = server.game.attacker.hand[0]
    result = server.handle_move(attacker_idx, json.dumps({"type": "play", "card": card_to_code(card)}))
    assert result is True
    c1.close()
    c2.close()
    server.stop()


def test_server_handle_invalid_move():
    server = GameServer("localhost", 15806)
    def run():
        server.start()
        server.accept_players()
        p1 = Player("P1")
        p2 = Player("P2")
        server.game = Game(p1, p2)
    t = threading.Thread(target=run)
    t.daemon = True
    t.start()
    time.sleep(0.1)
    c1 = socket.socket()
    c1.connect(("localhost", 15806))
    c2 = socket.socket()
    c2.connect(("localhost", 15806))
    time.sleep(0.3)
    attacker_idx = server.game.attacker_index
    result = server.handle_move(attacker_idx, json.dumps({"type": "play", "card": "INVALID"}))
    assert result is False
    c1.close()
    c2.close()
    server.stop()
