import socket
import threading
from app.game import Game
from app.player import Player
from app.protocol import encode_state, encode_message, decode_message, card_to_code, code_to_card


class GameServer:
    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port
        self.running = False
        self.connections = []
        self._bufs = []
        self.game = None
        self._server_sock = None

    def start(self):
        self._server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._server_sock.bind((self.host, self.port))
        self._server_sock.listen(2)
        self.running = True

    def stop(self):
        self.running = False
        if self._server_sock:
            self._server_sock.close()

    def accept_players(self):
        for _ in range(2):
            conn, _ = self._server_sock.accept()
            self.connections.append(conn)
            self._bufs.append(b"")

    def send_to(self, player_index: int, message: str):
        msg = message if message.endswith("\n") else message + "\n"
        self.connections[player_index].sendall(msg.encode())

    def recv_from(self, player_index: int) -> str:
        conn = self.connections[player_index]
        while b"\n" not in self._bufs[player_index]:
            chunk = conn.recv(1024)
            if not chunk:
                break
            self._bufs[player_index] += chunk
        buf = self._bufs[player_index]
        idx = buf.find(b"\n")
        if idx == -1:
            line, self._bufs[player_index] = buf, b""
        else:
            line, self._bufs[player_index] = buf[:idx], buf[idx + 1:]
        return line.decode().strip()

    def broadcast_state(self, whose_turn="attacker", message=""):
        g = self.game
        attacker_idx = g.attacker_index
        for i in range(2):
            is_attacker = (i == attacker_idx)
            if whose_turn == "attacker" and is_attacker:
                phase = "attack"
                your_turn = True
            elif whose_turn == "defender" and not is_attacker:
                unbeaten = any(d is None for _, d in g.table)
                phase = "defend" if unbeaten else "wait"
                your_turn = unbeaten
            else:
                phase = "wait"
                your_turn = False
            opponent_idx = 1 - i
            state = encode_state(
                hand=g.players[i].hand,
                table=g.table,
                trump_suit=g.trump_suit,
                deck_count=len(g.deck),
                opponent_count=len(g.players[opponent_idx].hand),
                your_turn=your_turn,
                phase=phase,
                message=message,
            )
            self.send_to(i, state)

    def handle_move(self, player_index: int, message: str) -> bool:
        try:
            data = decode_message(message)
            g = self.game
            msg_type = data.get("type")
            if msg_type == "play":
                card = code_to_card(data["card"])
                # find the actual card object in the player's hand by rank+suit
                player = g.players[player_index]
                actual_card = next(
                    (c for c in player.hand if c.rank == card.rank and c.suit == card.suit),
                    None
                )
                if actual_card is None:
                    self.send_to(player_index, encode_message("invalid", message="card not in hand"))
                    return False
                if player_index == g.attacker_index:
                    if not g.table:
                        g.attack(actual_card)
                    elif not g.add_attack(actual_card):
                        self.send_to(player_index, encode_message("invalid", message="cannot add attack"))
                        return False
                elif player_index == g.defender_index:
                    unbeaten = [(atk, i) for i, (atk, dfn) in enumerate(g.table) if dfn is None]
                    if not unbeaten:
                        self.send_to(player_index, encode_message("invalid", message="nothing to defend"))
                        return False
                    attack_card = unbeaten[0][0]
                    if not g.defend(attack_card, actual_card):
                        self.send_to(player_index, encode_message("invalid", message="card does not beat"))
                        return False
                return True
            elif msg_type == "take":
                if player_index == g.defender_index:
                    g.defender_takes()
                    return True
            elif msg_type == "pass":
                if player_index == g.attacker_index and g.all_beaten():
                    g.round_complete()
                    return True
            self.send_to(player_index, encode_message("invalid", message="invalid move"))
            return False
        except Exception:
            try:
                self.send_to(player_index, encode_message("invalid", message="error processing move"))
            except Exception:
                pass
            return False

    def game_loop(self):
        p1 = Player("Player 1")
        p2 = Player("Player 2")
        self.game = Game(p1, p2)
        self.broadcast_state()
        winner = None
        while True:
            winner = self.game.check_winner()
            if winner:
                break
            attacker_idx = self.game.attacker_index
            defender_idx = self.game.defender_index

            # attacker plays one card to open the round
            while True:
                raw = self.recv_from(attacker_idx)
                if self.handle_move(attacker_idx, raw):
                    self.broadcast_state(whose_turn="defender")
                    break
                self.broadcast_state(whose_turn="attacker")

            round_over = False
            while not round_over:
                winner = self.game.check_winner()
                if winner:
                    round_over = True
                    break

                # defender beats the unbeaten card or takes all
                while True:
                    raw = self.recv_from(defender_idx)
                    ok = self.handle_move(defender_idx, raw)
                    if ok:
                        try:
                            if decode_message(raw).get("type") == "take":
                                round_over = True
                        except Exception:
                            pass
                        self.broadcast_state(whose_turn="attacker" if round_over else "attacker")
                        break
                    self.broadcast_state(whose_turn="defender")

                if round_over:
                    break

                winner = self.game.check_winner()
                if winner:
                    round_over = True
                    break

                # attacker adds more cards or passes
                while True:
                    raw = self.recv_from(attacker_idx)
                    ok = self.handle_move(attacker_idx, raw)
                    if ok:
                        try:
                            if decode_message(raw).get("type") == "pass":
                                round_over = True
                        except Exception:
                            pass
                        self.broadcast_state(whose_turn="attacker" if round_over else "defender")
                        break
                    self.broadcast_state(whose_turn="attacker")

            if winner:
                break
        if winner:
            winner_idx = self.game.players.index(winner)
            self.send_to(winner_idx, encode_message("game_over", winner="you"))
            self.send_to(1 - winner_idx, encode_message("game_over", winner="opponent"))
