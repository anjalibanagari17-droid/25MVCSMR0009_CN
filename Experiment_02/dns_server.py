import socket

#create a TCP socket
server_socket = socket.socket(
    socket.AF_INET, 
    socket.SOCK_STREAM
)

#server IP address and port number
HOST="127.0.0.1"
PORT=5000

#Bind the socket to the address
server_socket.bind((HOST, PORT))

#listen for client connections
server_socket.listen(5)

print("DNS Server is running...")
print("waiting for client connections...")

while True:
    #accept a client connection
    client_socket, address = server_socket.accept()
    print("Connected to:", address)
    try:
        #receive the domain name from  client
        domain = client_socket.recv(1024).decode("utf-8", errors="ignore").strip()
        print("Received domain :", domain)

        #resolve the domain name to an IPv4 address
        ip_address = socket.gethostbyname(domain)
        print("Resolved IP address:", ip_address)

        #send the IP address back to the client
        client_socket.send(ip_address.encode())

        if ip_address:
            response="IP address(es): " + ", ".join(ip_address)
        else:
            response="no ip address found for the domain"

    except socket.gaierror:
        response="Error: Domain name could not be resolved."
        client_socket.send(response.encode())
    finally:
        #close the client socket
        client_socket.close()