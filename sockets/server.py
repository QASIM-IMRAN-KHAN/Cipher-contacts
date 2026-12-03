import socket
import sys

HOST = sys.argv[1] if len(sys.argv) > 1 else "0.0.0.0"
PORT = 9000


def get_my_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


my_ip = get_my_ip()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)

print(f"Server listening on {HOST}:{PORT}")
print(f"My LAN IP: {my_ip}")

try:
    while True:
        conn, addr = server.accept()
        client_ip, client_port = addr

        if client_ip == "127.0.0.1" or client_ip == my_ip:
            result = "LOCAL"
        else:
            result = "REMOTE"

        print(f"\nNew connection from {client_ip}:{client_port} -> {result}")

        msg = conn.recv(1024).decode()
        print(f"Client says: {msg}")
        conn.sendall(result.encode())

        while conn.recv(1024):
            pass

        print(f"{client_ip}:{client_port} disconnected")
        conn.close()
except KeyboardInterrupt:
    print("\nServer stopped")
finally:
    server.close()
