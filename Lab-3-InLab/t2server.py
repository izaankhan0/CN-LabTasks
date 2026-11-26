import socket

HOST = '127.0.0.1'
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"University Server listening on port {PORT}...")

conn, addr = server_socket.accept()
print(f"Connected by {addr}")

student_name = conn.recv(1024).decode('utf-8')
greeting = f"Welcome {student_name}! You are connected to the university server."
conn.sendall(greeting.encode('utf-8'))

conn.close()
server_socket.close()