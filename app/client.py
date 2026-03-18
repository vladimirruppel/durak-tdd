import json
import socket
from app.protocol import code_to_card


class GameClient:
    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port
        self._sock = None
        self._buf = b""

    def connect(self):
        self._sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._sock.connect((self.host, self.port))

    def send(self, message: str):
        msg = message if message.endswith("\n") else message + "\n"
        self._sock.sendall(msg.encode())

    def recv(self) -> str:
        while b"\n" not in self._buf:
            chunk = self._sock.recv(1024)
            if not chunk:
                break
            self._buf += chunk
        idx = self._buf.find(b"\n")
        if idx == -1:
            line, self._buf = self._buf, b""
        else:
            line, self._buf = self._buf[:idx], self._buf[idx + 1:]
        return line.decode().strip()

    def disconnect(self):
        if self._sock:
            self._sock.close()
            self._sock = None

    def _fmt(self, code: str) -> str:
        try:
            return str(code_to_card(code))
        except Exception:
            return code

    def display_state(self, state_dict: dict):
        trump = state_dict.get('trump', '')
        trump_symbols = {"Hearts": "♥", "Diamonds": "♦", "Clubs": "♣", "Spades": "♠"}
        trump_display = f"{trump}{trump_symbols.get(trump, '')}"
        print(f"\n=== Козырь: {trump_display} | Колода: {state_dict.get('deck_count')} | Соперник: {state_dict.get('opponent_count')} карт ===")
        table = state_dict.get("table", [])
        if table:
            print("Стол:")
            for pair in table:
                atk = self._fmt(pair.get("attack", "?"))
                dfn = pair.get("defense")
                if dfn:
                    print(f"  {atk} ← {self._fmt(dfn)}")
                else:
                    print(f"  {atk} ← [не покрыта]")
        else:
            print("Стол пуст")
        hand = state_dict.get("hand", [])
        print(f"Ваша рука: {' '.join(self._fmt(c) for c in hand)}")
        phase = state_dict.get("phase", "wait")
        msg = state_dict.get("message", "")
        if msg:
            print(f"Сообщение: {msg}")
        print(f"Фаза: {phase}")

    def game_loop(self):
        while True:
            raw = self.recv()
            if not raw:
                print("Соединение разорвано")
                break
            data = json.loads(raw)
            msg_type = data.get("type")
            if msg_type == "state":
                self.display_state(data)
                if data.get("your_turn"):
                    phase = data.get("phase")
                    if phase == "attack":
                        print("Введите карту для атаки (напр. 7H) или 'pass' для паса:")
                    elif phase == "defend":
                        print("Введите карту для защиты (напр. 8H) или 'take' чтобы взять:")
                    user_input = input("> ").strip()
                    if user_input.lower() == "pass":
                        self.send(json.dumps({"type": "pass"}))
                    elif user_input.lower() == "take":
                        self.send(json.dumps({"type": "take"}))
                    else:
                        self.send(json.dumps({"type": "play", "card": user_input.upper()}))
            elif msg_type == "invalid":
                print(f"Неверный ход: {data.get('message')}")
            elif msg_type == "game_over":
                winner = data.get("winner")
                if winner == "you":
                    print("Вы победили!")
                else:
                    print("Вы проиграли!")
                break
