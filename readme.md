# UDP Chat Application

A simple UDP-based chat application written in Python using socket programming.

## Features

* UDP client-server communication
* Connectionless messaging
* Send and receive messages using datagrams
* Multiple clients can communicate with the server
* Demonstrates packet-based networking

## Technologies Used

* Python 3
* Socket Programming
* UDP (User Datagram Protocol)

## Concepts Learned

* `socket.AF_INET`
* `socket.SOCK_DGRAM`
* `bind()`
* `sendto()`
* `recvfrom()`
* IP addresses and ports
* Connectionless communication
* Packet transmission
* Packet loss and reliability differences between TCP and UDP

## Project Structure

udp-chat/
├── udp_server.py
├── udp_client.py
└── README.md

## How to Run

### Start the Server

```bash
python3 udp_server.py
```

### Start the Client

```bash
python3 udp_client.py
```

## Example

Client:

```text
You: hello
Packet received
```

Server:

```text
('127.0.0.1', 53122): hello
```

## Key Difference from TCP

Unlike TCP, UDP does not establish a connection before sending data.

TCP provides:

* Reliability
* Ordered delivery
* Error recovery

UDP provides:

* Lower latency
* Less overhead
* No delivery guarantees

## Learning Outcome

This project helped me understand how connectionless communication works, how packets are routed using IP addresses and ports, and why applications such as online games, VoIP, and live streaming often use UDP instead of TCP.


<img width="773" height="204" alt="image" src="https://github.com/user-attachments/assets/ea766cf6-54e7-4b59-9c41-43035a6018dc" />

<img width="739" height="282" alt="image" src="https://github.com/user-attachments/assets/76ff28a4-de4f-487c-ad9a-8e386c75491a" />



