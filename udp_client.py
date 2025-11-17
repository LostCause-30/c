import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('127.0.0.1', 6000)

while True:
    msg = input("You: ")
    client_socket.sendto(msg.encode(), server_address)
    if msg.lower() == "exit":
        print("Chat ended.")
        break
    
    data, _ = client_socket.recvfrom(1024)
    reply = data.decode()
    if reply.lower() == "exit":
        print("Server ended the chat.")
        break
    print("Server:", reply)

client_socket.close()