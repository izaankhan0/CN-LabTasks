import socket

SERVER_IP = '127.0.0.1'
PORT = 5001

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, PORT))
print("Connected to chat! Type 'bye' to exit.")

while True:
    msg = input("Client (You): ")
    client_socket.sendall(msg.encode('utf-8'))
    if msg.lower() == 'bye':
        print("You ended the chat.")
        break

    reply = client_socket.recv(1024).decode('utf-8')
    if not reply or reply.lower() == 'bye':
        print("Server ended the chat.")
        break
    print(f"Server: {reply}")

client_socket.close()