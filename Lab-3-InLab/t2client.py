import socket

SERVER_IP = '127.0.0.1'
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, PORT))

name = input("Enter student name: ")
client_socket.sendall(name.encode('utf-8'))

response = client_socket.recv(1024).decode('utf-8')
print("Server:", response)

client_socket.close()