import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ("127.0.0.1", 5295)

message = input("Enter message: ")

client_socket.sendto(message.encode(), server_address)

response, server_address = client_socket.recvfrom(1024)

print("Response from server:", response.decode())

client_socket.close()