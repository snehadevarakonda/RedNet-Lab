import socket

HOST = "0.0.0.0"
PORT = 2222

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen(5)

print(f"TCP service running on port {PORT}")

while True:

    client, addr = server.accept()

    print("Connection from", addr)

    banner = "Custom TCP Service v1.0\n"

    client.send(banner.encode())

    client.close()
