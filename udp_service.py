import socket

HOST = "0.0.0.0"
PORT = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind((HOST, PORT))

print(f"UDP server running on port {PORT}")

while True:

    data, addr = server.recvfrom(1024)

    print("Received from", addr)

    server.sendto(b"UDP response", addr)
