import sys
import threading
from app.server import GameServer
from app.client import GameClient


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py host PORT")
        print("       python main.py join IP PORT")
        sys.exit(1)

    mode = sys.argv[1]

    if mode == "host":
        port = int(sys.argv[2])
        server = GameServer("localhost", port)
        print(f"Запуск сервера на порту {port}...")
        server.start()

        def server_thread():
            print("Ожидание второго игрока...")
            server.accept_players()
            print("Оба игрока подключились! Начинаем игру.")
            server.game_loop()

        t = threading.Thread(target=server_thread, daemon=True)
        t.start()

        client = GameClient("localhost", port)
        client.connect()
        client.game_loop()
        client.disconnect()
    elif mode == "join":
        host = sys.argv[2]
        port = int(sys.argv[3])
        client = GameClient(host, port)
        print(f"Подключение к {host}:{port}...")
        client.connect()
        print("Подключено! Ожидание начала игры...")
        client.game_loop()
        client.disconnect()
    else:
        print(f"Неизвестный режим: {mode}")
        sys.exit(1)


if __name__ == "__main__":
    main()
