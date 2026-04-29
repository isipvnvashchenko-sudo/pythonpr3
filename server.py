import socket
import threading

clients = []
client_lock = threading.Lock()

def broadcast(message, sender_socket):
    with client_lock:
        for client in clients:
            if client != sender_socket:
                try:
                    client.send(message)
                except:
                    pass

def handle_client(client_socket, client_addrs):
    try:
        client_socket.send("Добро пожаловать в чат!".encode("utf-8"))
        broadcast(f"Клиент {client_addrs} присоединился к чату".encode("utf-8"), client_socket)
        
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            message = data.decode("utf-8")
            print(f"от клиента {client_addrs} пришло сообщение: {message}")
            broadcast(f"[{client_addrs}]: {message}".encode("utf-8"), client_socket)
    except (ConnectionResetError, OSError):
        pass
    finally:
        with client_lock:
            if client_socket in clients:
                clients.remove(client_socket)
        client_socket.close()
        print(f"Клиент {client_addrs} отключен")
        broadcast(f"Клиент {client_addrs} покинул чат".encode("utf-8"), None)

socket_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
socket_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
socket_server.bind(("127.0.0.1", 5000))
socket_server.listen()
print("сервер ждет подключение")

while True:
    client_socket, client_addrs = socket_server.accept()
    print(f"Клиент {client_addrs} подключен")
    with client_lock:
        clients.append(client_socket)
    thread = threading.Thread(target=handle_client, args=(client_socket, client_addrs), daemon=True)
    thread.start()