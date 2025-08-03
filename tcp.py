import socket

def client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1', 9999))  

    while True:
        message = input('You: ')
        client.send(message.encode('utf-8'))
        if message.lower() == 'exit':
            print("Disconnected from server.")
            break
        reply = client.recv(1024).decode('utf-8')
        print(f"Server: {reply}")
    client.close()

def server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('127.0.0.1', 9999))  
    server.listen(1)

    print("Server is listening on port 9999...")
    conn, addr = server.accept()
    print(f"Connected by {addr}")

    while True:
        data = conn.recv(1024).decode('utf-8')
        if not data or data.lower() == 'exit':
            print("Client disconnected.")
            break
        print(f"Client: {data}")
        reply = input("You: ")
        conn.send(reply.encode('utf-8'))
    conn.close()
    server.close()

if __name__ == "__main__":
    choice = input("Start as (s)erver or (c)lient? ")
    if choice.lower() == 'c':
        client()
    elif choice.lower() == 's':
        server()
    else:
        print("Invalid choice. Please enter 's' or 'c'.")
