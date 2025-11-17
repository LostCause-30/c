import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = ('127.0.0.1', 5000)
server_socket.bind(server_address)
server_socket.listen(1)

print("TCP Server is listening on", server_address)
conn, addr = server_socket.accept()
print("Connected to:", addr)

while True:
    data = conn.recv(1024).decode()
    if not data or data.lower() == "exit":
        print("Client ended the chat.")
        break
    
    print("Client:", data)
    msg = input("You: ")
    conn.send(msg.encode())
    if msg.lower() == "exit":
        print("Chat ended.")
        break

conn.close()
server_socket.close()