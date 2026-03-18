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
