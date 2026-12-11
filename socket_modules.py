import socket       # Used to establish network connections and perform socket operations
import time         # Used to handle time delays and read timestamps 
import threading    # Used to listen and send data simultaneously 
import ntplib       # Chose this library to easily retrieve time information from SNTP time servers


# MODULE A: Machine Information | Source files used: 01-getinfo.py and 02-getip.py

def get_machine_info(log_callback):

    try:
        host_name = socket.gethostname() 
        ip_address = socket.gethostbyname(host_name)
        
        # Displaying the retrieved data in the interface as logs
        log_callback(f"Host name: {host_name}")
        log_callback(f"IP address: {ip_address}")
        
        # Adding a heading to display network interfaces
        log_callback("\nNetwork Interfaces:")
        
        # Retrieving details of all network adapters connected to the device (Wi-Fi, Ethernet, etc.) using the getaddrinfo function
        interfaces = socket.getaddrinfo(host_name, None)
        
        # Filtering unique IPs by converting the list into a set to prevent duplicate IPs from being displayed
        unique_ips = set([info[4][0] for info in interfaces])
        
        # Iterating over the list of unique IPs and displaying each active network interface IP in the interface
        for ip in unique_ips:
            log_callback(f"- Bound IP: {ip}")

        # Adding warning information     
    except Exception as e:
        log_callback(f"[Error] Information could not be retrieved: {e}")




# MODULE B: Echo Test | Source files used: 13-server-tcp.py and 13-client-tcp.py

def run_echo_server(port, recv_buf):

    # Echo server function receives data from the client and sends it back
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Binding the socket I created to the local address and the port received as a parameter 
        server.bind(('127.0.0.1', port))
        
        # 1 indicates that at most one client can wait in the queue
        server.listen(1)
        
        client, addr = server.accept()
        
        # Receiving data from the client with a specified buffer size
        data = client.recv(recv_buf)
        
        if data:
            client.sendall(data)
            
        # Closing the client connection and then the server when finished
        client.close()
        server.close()

    except:
        pass 

def run_echo_client(message, port, settings, log_callback):

    # Client function that sends a message and verifies the echoed message
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.settimeout(settings['timeout'])
        
        # Connecting to the specified local address and port
        client.connect(('127.0.0.1', port))
        
        log_callback(f"Sent: {message}")
        
        # Converting the string text to UTF-8 bytes and sending it to the server in a single operation
        client.sendall(message.encode('utf-8'))
        
        # Receiving the response echoed by the server and converting it back to readable text
        response = client.recv(settings['recv_buf']).decode('utf-8')
        
        log_callback(f"Received: {response}")
        
        # Comparing the sent message with the received message
        if message == response:
            log_callback(">>> Connection successful, data matches.")
        else:
            log_callback(">>> Error: Data mismatch!")
            
        client.close()
    except Exception as e:
        log_callback(f"[Error] Connection failed: {e}")

def start_echo_test(message, settings, log_callback):
    # Function that runs and tests the server and client at the same time
    port = 9999
    
    threading.Thread(target=run_echo_server, args=(port, settings['recv_buf']), daemon=True).start()
    time.sleep(0.5)
    threading.Thread(target=run_echo_client, args=(message, port, settings, log_callback), daemon=True).start()



    
# MODULE C: SNTP Time Synchronization | Source files used: 10-ntp.py and the ntplib library

def get_sntp_time(settings, log_callback):
    try:
        log_callback("Sending request to pool.ntp.org...")  # Informing the interface that the request has started
        
        ntp_client = ntplib.NTPClient()         # Creating an NTP client object from the ntplib library
        
        # Sending a request to pool.ntp.org and retrieving the timeout duration from the settings
        response = ntp_client.request('pool.ntp.org', version=3, timeout=settings['timeout'])
        
        log_callback("Response Received: Success!")
        log_callback(f"Server Time: {time.ctime(response.tx_time)}")
    
        # Displaying the local time of our computer for comparison with the server time
        log_callback(f"Local Time:  {time.ctime()}")
        
    except ntplib.NTPException:
        log_callback("[Error] Failed to get response from NTP Server or Timeout.")
    except Exception as e:
        log_callback(f"[Error] Socket Error: {e}")




# MODULE D: Simple Chat | Source files used: 13-server-tcp.py, 13-client-tcp.py, and 14-chat.py

def save_chat_to_file(message):

    # Helper function that performs the "save chat to file" task in the instructions
    try:
        with open("chat_log.txt", "a", encoding="utf-8") as f:    # Opening the file in append mode to add new messages without deleting old ones
            current_time = time.ctime()
            f.write(f"[{current_time}] {message}\n")
    except:
        pass

def chat_receive_loop(conn, recv_buf, log_callback):
    # Infinite loop that continuously listens for incoming messages in the chat room 
    while True:
        try:
            data = conn.recv(recv_buf).decode('utf-8')
            
            if data:
                msg = f"[Remote]: {data}"
                
                log_callback(msg)
                
                save_chat_to_file(msg)  # Saving the incoming message to the file
            else:
                break
        except:
            break
            
    # Informing the interface when the loop breaks, meaning the chat has ended
    log_callback("[System] Connection lost.")

def start_chat_server(settings, log_callback, connection_callback):

    # Function that allows us to start as the server in the chat
    def server_loop():
        try:
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(('127.0.0.1', 8888))
            server.listen(1)
            
            # Informing the interface that listening mode has started
            log_callback("[System] Server started, waiting for client...")
            
            conn, addr = server.accept()
            
            # Passing the connection object to the interface so it can be used to send messages
            connection_callback(conn)
            
            log_callback(f"[System] Client connected: {addr}")
            
            # Starting the listening loop to wait for incoming messages
            chat_receive_loop(conn, settings['recv_buf'], log_callback)
            
        except Exception as e:
            log_callback(f"[Error] Server Error: {e}")
            
    # Running this server wait operation in a separate background thread to prevent the main program from freezing
    threading.Thread(target=server_loop, daemon=True).start()

def start_chat_client(settings, log_callback, connection_callback):
    # Function that allows us to connect to an existing server as a client in the chat
    def client_loop():
        try:
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect(('127.0.0.1', 8888))
            
            connection_callback(client)
            log_callback("[System] Connected to server.")
            
            # Starting the listening loop to wait for incoming messages
            chat_receive_loop(client, settings['recv_buf'], log_callback)
            
        except Exception as e:
            log_callback(f"[Error] Connection Error: {e}")
            
    threading.Thread(target=client_loop, daemon=True).start()




# MODULE E: Error Management and Settings | Source files used: 13-server-tcp.py, 13-client-tcp.py, and 14-chat.py

def test_socket_settings(settings, log_callback):
    # Function that opens a temporary socket to test the settings entered by the user through the GUI
    try:
        # Creating a regular TCP socket for testing purposes
        test_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Switching between blocking and non-blocking modes
        # Setting the socket to non-blocking mode first so operations return immediately
        test_sock.setblocking(False) 
        test_sock.settimeout(settings['timeout'])
        
        test_sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, settings['send_buf'])
        test_sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, settings['recv_buf'])
        
        # Reading back the values I just set from the operating system (logging task)
        log_callback(f"[Success] New Timeout: {test_sock.gettimeout()}")
        log_callback(f"[Success] New Send Buffer: {test_sock.getsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF)}")
        log_callback(f"[Success] New Recv Buffer: {test_sock.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF)}")
        
        test_sock.close()
        
        # Returning True to notify the interface that the operation was successful
        return True
    except Exception as e:
        log_callback(f"[Error] Failed to apply setting: {e}")
        return False


# ADDITIONAL REFERENCES AND EXTERNAL RESOURCES 

# During the project development process, in addition to the course notes, 
# research was conducted from the following official documentation and platforms:

# 1. Threading Logic (For Modules B and D):
#    Python Official Documentation: https://docs.python.org/3/library/threading.html

# 2. Advanced Socket Settings (getaddrinfo, setsockopt, SO_REUSEADDR) (For Modules A, B, E):
#    Python Socket Library Guide: https://docs.python.org/3/library/socket.html
#    Real Python Socket Programming Tutorial: https://realpython.com/python-sockets/

# 3. SNTP Time Synchronization (For Module C):
#    ntplib Official PyPI Page and Usage Examples: https://pypi.org/project/ntplib/

# 4. Non-Blocking and Timeout Transitions (For Module E):
#    GeeksforGeeks Socket Timeout Guide: https://www.geeksforgeeks.org/socket-programming-python/
