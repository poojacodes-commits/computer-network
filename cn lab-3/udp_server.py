import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_socket.bind(("127.0.0.1", 5295))

print("UDP Server is running...")

while True:
    data, client_address = server_socket.recvfrom(1024)

    print("Message from client:", data.decode())

    response = "Message received successfully"

    server_socket.sendto(response.encode(), client_address)