import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = ('127.0.0.1', 5000)
client_socket.connect(server_address)

while True:
    msg = input("You: ")
    client_socket.send(msg.encode())
    if msg.lower() == "exit":
        print("Chat ended.")
        break

    data = client_socket.recv(1024).decode()
    if not data or data.lower() == "exit":
        print("Server ended the chat.")
        break
    print("Server:", data)

client_socket.close()