import socket

def start_client(host='127.0.0.1', port=65432):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        message = "Привет, сервер!"
        s.sendall(message.encode('utf-8'))
        data = s.recv(1024)
        print(f"Получен ответ от сервера: {data.decode('utf-8')}")

if __name__ == "__main__":
    start_client()
