import socket

SERVER_IP = "127.0.0.1"
PORT = 5555

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

while True:

    text = input("You: ")

    client.sendto(
        text.encode(),
        (SERVER_IP, PORT)
    )

    response, addr = client.recvfrom(1024)

    print(response.decode())
