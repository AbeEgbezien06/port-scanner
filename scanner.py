import socket
#socket is a module in the python library that provides low-level networking interfaces  


#create a dictionary of common ports and their names
PORT_NAMES = {
    21 : "FTP",
    22 : "SSH",
    23 : "Telnet",
    25 : "SMTP",
    53 : "DNS",
    80 : "HTTP",
    110 : "POP3",
    443 : "HTTPS",
    445 : "SMB",
    3308 : "My SQL"

}

#loop through the ports in the dictionary ,send a connection and scan them
for port in PORT_NAMES:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #Create a socket object
    s.settimeout(1) #set a timeout of 1 second for the connection attempt 

    status = s.connect_ex(("127.0.0.1", port)) 
    #atempt to connnect to the port on the localhost and return the status of the connection attempt

    if status == 0: #if the connection was successful
        print(f"port {port} is open ({PORT_NAMES[port]})")
    else:
        print(f"port {port} is closed ({PORT_NAMES[port]})")