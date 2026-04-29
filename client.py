import socket
import threading
import sys

def receive_client(client_socket):
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print('\nСервер отключил вас')
                break
            print('\n' + data.decode("utf-8"))
        except (ConnectionAbortedError, OSError):
            print('\nСоединение потеряно', flush=True)
            break
    client_socket.close()
    sys.exit()

def send_client(client_socket):
    while True:
        try:
            message = input()
            if message.strip():
                client_socket.send(message.encode("utf-8"))
        except (KeyboardInterrupt, OSError):
            print('\nКлиент отключен')
            break
    client_socket.close()
    sys.exit()

try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(("127.0.0.1", 5000))
except Exception:
    print("Не удалось подключиться к серверу")
    sys.exit()

receive_thread = threading.Thread(target=receive_client, args=(client_socket,), daemon=True)
receive_thread.start()

send_client(client_socket)