import socket

HOST = "192.168.1.101"  # Replace with the server's IP
PORT = 61005

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
client_socket.sendall(b"Hello from client!")
data = client_socket.recv(1024)
print("Received from server:", data.decode())

client_socket.close()
