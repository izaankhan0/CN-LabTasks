import socket

HOST = '127.0.0.1'
PORT = 5001

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print("Chat Server waiting for connection...")

conn, addr = server_socket.accept()
print(f"Student connected from {addr}")

while True:
    client_msg = conn.recv(1024).decode('utf-8')
    if not client_msg or client_msg.lower() == 'bye':
        print("Client ended the chat.")
        break
    print(f"Client: {client_msg}")

    reply = input("Server (You): ")
    conn.sendall(reply.encode('utf-8'))
    if reply.lower() == 'bye':
        print("You ended the chat.")
        break

conn.close()
server_socket.close()