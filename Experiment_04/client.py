
import socket
import os

HOST = '127.0.0.1'
PORT = 5001

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to server!")

while True:
    print("\n1. Send Text")
    print("2. Send File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        message = input("Enter message: ")
        data = message.encode()

        client.sendall(b'1')
        client.sendall(len(data).to_bytes(4, 'big'))
        client.sendall(data)

        print(client.recv(1024).decode())

    elif choice == '2':
        path = input("Enter file path: ")

        if not os.path.isfile(path):
            print("File not found!")
            continue

        filename = os.path.basename(path)
        name_data = filename.encode()

        with open(path, "rb") as file:
            data = file.read()

        client.sendall(b'2')
        client.sendall(len(name_data).to_bytes(2, 'big'))
        client.sendall(name_data)
        client.sendall(len(data).to_bytes(8, 'big'))
        client.sendall(data)

        print(client.recv(1024).decode())

    elif choice == '3':
        client.sendall(b'3')
        print("Disconnected from server.")
        break

    else:
        print("Invalid choice!")

client.close()
