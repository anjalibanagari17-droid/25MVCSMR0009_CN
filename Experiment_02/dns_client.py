import socket

# server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# create a TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
try:
    # connect to the server
    client_socket.connect((HOST, PORT))

    # Accept domain name from the user
    domain = input("Enter a domain name: ").strip()

    # send the domain name to the server
    client_socket.sendall(domain.encode())

    # receive the IP address from the server
    response = client_socket.recv(4096).decode()

    # Display result
    print("\nDNS Resolution Result:")
    print(response)
except ConnectionRefusedError:
    print("Error:DNS Server is not running.")
except OSError as error:
    print("Network Error:", error)
finally:
    # close the socket
    client_socket.close()