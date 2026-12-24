# Socket Programming in C

Socket programming enables communication between processes using sockets. A server listens at an address and port, and a client initiates a connection. This client-server model is used in applications such as messaging and streaming.

## Components of Socket Programming

A socket is a communication endpoint. An IPv4 endpoint can be written as an address and port, for example `192.168.1.1:8080`.

| Socket type | Description |
| --- | --- |
| TCP stream socket | Reliable, ordered, connection-oriented byte stream |
| UDP datagram socket | Connectionless messages without guaranteed delivery or ordering |

## Server and Client Workflow

The server creates a socket, optionally sets options, binds an address, listens, and accepts a connection. The client creates a socket and connects to the server. Both sides can exchange data and close their sockets.

| Function | Purpose |
| --- | --- |
| `socket()` | Create a socket |
| `setsockopt()` | Set a socket option |
| `bind()` | Assign a local address |
| `listen()` | Queue incoming connections |
| `accept()` | Obtain a connected socket |
| `connect()` | Connect to a server |
| `send()` / `recv()` | Transfer bytes |
| `close()` | Release the descriptor on POSIX |

## Creating a Server

For IPv4 TCP, use `AF_INET`, `SOCK_STREAM`, and protocol 0. `bind()` associates the socket with an address. `listen()` sets the pending-connection backlog, and `accept()` returns a new connected descriptor.

### server.c

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#define PORT 8080

int main(void) {
    int server_fd = socket(AF_INET, SOCK_STREAM, 0);
    if (server_fd == -1) {
        perror("socket");
        return 1;
    }

    int opt = 1;
    if (setsockopt(server_fd, SOL_SOCKET, SO_REUSEADDR,
                   &opt, sizeof opt) == -1) {
        perror("setsockopt");
        close(server_fd);
        return 1;
    }

    struct sockaddr_in address = {0};
    address.sin_family = AF_INET;
    address.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    address.sin_port = htons(PORT);

    if (bind(server_fd, (struct sockaddr *)&address, sizeof address) == -1 ||
        listen(server_fd, 3) == -1) {
        perror("bind or listen");
        close(server_fd);
        return 1;
    }

    int connected = accept(server_fd, NULL, NULL);
    if (connected == -1) {
        perror("accept");
        close(server_fd);
        return 1;
    }

    char buffer[1024];
    ssize_t n = recv(connected, buffer, sizeof buffer - 1, 0);
    if (n > 0) {
        buffer[n] = '\0';
        puts(buffer);
        const char reply[] = "Hello from server";
        if (send(connected, reply, sizeof reply - 1, 0) == -1) {
            perror("send");
        }
    } else if (n < 0) {
        perror("recv");
    }

    close(connected);
    close(server_fd);
    return n > 0 ? 0 : 1;
}
```

## Creating a Client

The client calls `connect()` with the server's address and port, then sends and receives data.

### client.c

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <sys/socket.h>
#include <unistd.h>

#define PORT 8080

int main(void) {
    int fd = socket(AF_INET, SOCK_STREAM, 0);
    if (fd == -1) {
        perror("socket");
        return 1;
    }

    struct sockaddr_in address = {0};
    address.sin_family = AF_INET;
    address.sin_port = htons(PORT);
    if (inet_pton(AF_INET, "127.0.0.1", &address.sin_addr) != 1) {
        fprintf(stderr, "Invalid address\n");
        close(fd);
        return 1;
    }

    if (connect(fd, (struct sockaddr *)&address, sizeof address) == -1) {
        perror("connect");
        close(fd);
        return 1;
    }

    const char message[] = "Hello from client";
    if (send(fd, message, sizeof message - 1, 0) == -1) {
        perror("send");
        close(fd);
        return 1;
    }

    char buffer[1024];
    ssize_t n = recv(fd, buffer, sizeof buffer - 1, 0);
    if (n > 0) {
        buffer[n] = '\0';
        puts(buffer);
    } else if (n < 0) {
        perror("recv");
    }

    close(fd);
    return n > 0 ? 0 : 1;
}
```

## Compiling and Running

On a POSIX system, compile both files and start the server before the client in another terminal.

```sh
gcc server.c -o server
gcc client.c -o client
./server
```

In the second terminal, run `./client`.

**Example output**

```text
Server: Hello from client
Client: Hello from server
```

> [!IMPORTANT]
> TCP is a byte stream. A single `send()` or `recv()` may transfer fewer bytes than requested. These small examples illustrate the connection flow. Applications need loops and a message framing protocol to transfer complete messages reliably.

## Common Issues

- **Connection failures** — Check that the server is running and the address and port match.
- **Binding errors** — The address or port may already be in use. Choose an available port or stop the other application.
- **Blocking sockets** — Calls such as `accept()` and `recv()` may wait for a connection or data. Nonblocking operation is available when needed.
