import socket

HOST = "0.0.0.0"
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind((HOST, PORT))

print("UDP Server Running...")

while True:

    message, addr = server.recvfrom(1024)

    print(f"{addr}: {message.decode()}")

    server.sendto(
        b"Packet received",
        addr
    )
