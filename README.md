# Network Diagnostic and Tool Package

This project is a network diagnostic tool prepared for the CEN322 Network Programming course. It combines Python socket programming, machine information retrieval, Echo test, SNTP time query, local chat, socket settings, and error management features into a single graphical user interface.

## Project Goals

The project performs the following network programming tasks:

- Display the local machine's name, IP address, and network interfaces
- Perform TCP-based Echo client/server test
- Retrieve SNTP time information from `pool.ntp.org`
- Start a local chat in server or client mode
- Log chat messages to a file with timestamps
- Test socket timeout, send/receive buffer, and blocking/non-blocking settings
- Gracefully handle errors caused by invalid settings

## Project Structure

```text
netProg/
├── guı.py                 # Graphical user interface and tab management
├── socket_modules.py      # Network operations and module functions
├── chat_log.txt           # Chat messages log file with timestamps
├── images/                # Test screenshots for modules
└── README.md
```

## Requirements

- Python 3.x (version used in development environment: `3.13.5`)
- `ntplib` package (version used in development environment: `0.4.0`)
- Internet connection for SNTP time queries

To install the required package:

```bash
pip install ntplib==0.4.0
```

> Note: `socket`, `time` and `threading` are Python standard libraries; they do not need to be installed.

## Running

Open a terminal in the project directory and execute the following command:

```bash
python guı.py
```

## Modules and Usage

### 1. Machine Information

The `Get Information` button shows the local machine's hostname, IP address, and network interfaces in the log area.

![Machine Information test output](images/machine.png)

### 2. Echo Test

1. Enter a message in the **Test Message** field.
2. Press the `Run Test` button.
3. The application sends the message to the local Echo server, reads the returned message, and compares the two texts.

On successful operation, the message `Connection successful, data matches.` is displayed.

![Echo Test output](images/echo.png)

### 3. SNTP Time Check

Press the `Get Time from pool.ntp.org` button to send a request to the `pool.ntp.org` server. The application shows both the time received from the server and the local system time.

![SNTP Time Check output](images/SNTP.png)

### 4. Chat

The Chat module operates over a TCP connection on the local computer.

1. Start the application in two separate windows.
2. In the first window, press the `Start as Server` button.
3. Observe the log indicating that the server is waiting for a client.
4. In the second window, press the `Connect as Client` button.
5. After the connection is established, type a message and send it with the `Send` button.

Chat messages are displayed in the interface and also saved to the `chat_log.txt` file with timestamps.

![Chat server output](images/chat_1.png)

![Chat client output](images/chat_2.png)

### 5. Socket Settings

In this tab, timeout, send buffer (`send buffer`) and receive buffer (`receive buffer`) values can be configured.

1. Enter the desired valid values.
2. Press the `Apply & Save Settings` button.
3. The application applies the settings to the socket and displays the current values read from the operating system in the log area.

![Socket Settings output](images/socket.png)

### 6. Error Management

The `Trigger Setting Error` button deliberately uses invalid timeout and buffer values to demonstrate error handling. The application does not crash; it catches the error and writes an informative message to the log area.

Expected sample output:

```text
[Error] Failed to apply setting: Timeout value out of range
```

![Error Management output](images/error.png)

## Chat Log File

All messages sent and received in the Chat module are recorded in the `chat_log.txt` file with date/time stamps. This feature allows the chat history to be reviewed later.

![chat_log.txt example](images/chat_log.png)

## Design and Modularity

- `socket_modules.py`: Contains network connections, Echo, SNTP, Chat, settings testing, and error handling logic.
- `guı.py`: Manages the graphical user interface, tabs, user inputs, and log displays. This separation keeps the network logic independent from the UI, making the code more readable.
- The graphical user interface is user-friendly with a tabbed layout and a clearable log area. Writing chat logs to a file also adds an extra reporting feature to the project.
