import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5000))
server.listen(1)
conn, addr = server.accept()

while True:
    data = conn.recv(1024).decode()
    print(data)

    msg = input("Server: ")
    conn.send(msg.encode())
    if msg.lower() == "exit":
        print("Chat ended.")
        break

conn.close()
server.close()
