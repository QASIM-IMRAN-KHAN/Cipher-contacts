import socket
import sys

if len(sys.argv) < 2:
    print("Usage: python client.py <server_ip>")
    sys.exit(1)

server_ip = sys.argv[1]
PORT = 9000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.settimeout(5)

try:
    client.connect((server_ip, PORT))
except ConnectionRefusedError:
    print("Connection refused")
    sys.exit(1)
except socket.timeout:
    print("Connection timed out (check firewall)")
    sys.exit(1)

client.settimeout(None)

my_ip, my_port = client.getsockname()
print(f"Connected to {server_ip}:{PORT} from {my_ip}:{my_port}")

client.sendall(f"Hello from {socket.gethostname()}".encode())
reply = client.recv(1024).decode()
print(f"Server replied: {reply}")

input("Press Enter to disconnect...")
client.close()
