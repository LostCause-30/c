import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('127.0.0.1', 6000)
server_socket.bind(server_address)
print("UDP Server is listening on", server_address)

while True:
    data, addr = server_socket.recvfrom(1024)
    msg = data.decode()
    if msg.lower() == "exit":
        print("Client ended the chat.")
        break
    print("Client:", msg)

    reply = input("You: ")
    server_socket.sendto(reply.encode(), addr)
    if reply.lower() == "exit":
        print("Chat ended.")
        break

server_socket.close()