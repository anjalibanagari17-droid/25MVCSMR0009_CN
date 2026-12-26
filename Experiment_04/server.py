
import socket
import os

HOST = '127.0.0.1'
PORT = 5001

def receive_exact(conn, size):
    data = b''
    while len(data) < size:
        part = conn.recv(size - len(data))
        if not part:
            raise ConnectionError("Connection closed unexpectedly")
        data += part
    return data

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Server is waiting for connection...")

conn, addr = server.accept()
print("Connected to:", addr)

os.makedirs("received_files", exist_ok=True)

try:
    while True:
        choice = conn.recv(1)

        if not choice:
            break

        if choice == b'1':
            size = int.from_bytes(receive_exact(conn, 4), 'big')
            message = receive_exact(conn, size).decode()
            print("Client message:", message)
            conn.sendall(b"Message received successfully")

        elif choice == b'2':
            name_size = int.from_bytes(receive_exact(conn, 2), 'big')
            filename = receive_exact(conn, name_size).decode()
            filename = os.path.basename(filename)

            file_size = int.from_bytes(receive_exact(conn, 8), 'big')

            path = os.path.join("received_files", filename)

            with open(path, "wb") as file:
                remaining = file_size

                while remaining > 0:
                    data = conn.recv(min(4096, remaining))
                    if not data:
                        raise ConnectionError("File transfer interrupted")
                    file.write(data)
                    remaining -= len(data)

            print("File received successfully:", filename)
            conn.sendall(b"File received successfully")

        elif choice == b'3':
            print("Client disconnected.")
            break

finally:
    conn.close()
    server.close()
