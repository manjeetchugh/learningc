# Signals in C

A signal is a notification delivered to a process or thread about an event. Signals can arise from user actions such as Ctrl+C, program faults, or another process.

## Signal Handling

A program can choose how to respond to many signals by installing a handler using `signal()` from `<signal.h>`. Some signals cannot be caught or ignored on POSIX systems.

## Default Signal Actions

Depending on the signal and operating system, the default action may be to

- Ignore the signal.
- Terminate the process, possibly producing a core dump.
- Stop the process.
- Continue a stopped process.

For example, Ctrl+C in a terminal typically sends `SIGINT`, whose default action is to terminate the process.

## User-Defined Signal Handlers

A handler returns `void` and accepts an `int` identifying the signal.

```c
signal(type, handler);
```

The following POSIX example records an interrupt and exits the loop after Ctrl+C.

```c
#include <signal.h>
#include <stdio.h>
#include <unistd.h>

volatile sig_atomic_t interrupted = 0;

void handle_interrupt(int sig) {
    (void)sig;
    interrupted = 1;
}

int main(void) {
    if (signal(SIGINT, handle_interrupt) == SIG_ERR) {
        fprintf(stderr, "Could not install signal handler\n");
        return 1;
    }

    while (!interrupted) {
        puts("Hello World!");
        sleep(1);
    }

    puts("Caught SIGINT");
    return 0;
}
```

**Example output**

```text
Hello World!
Hello World!
Caught SIGINT
```

> [!CAUTION]
> Signal handlers may run asynchronously. Keep them within the operations permitted by the applicable C or POSIX rules. A `volatile sig_atomic_t` flag lets the main program perform ordinary I/O after the handler returns.

## Generate Signals with raise()

`raise()` sends a signal to the calling process or thread. It is declared in `<signal.h>` and returns zero on success or nonzero on failure.

```c
#include <signal.h>
#include <stdio.h>

volatile sig_atomic_t received = 0;

void handle_interrupt(int sig) {
    (void)sig;
    received = 1;
}

int main(void) {
    if (signal(SIGINT, handle_interrupt) == SIG_ERR) {
        return 1;
    }
    if (raise(SIGINT) != 0) {
        return 1;
    }
    if (received) {
        puts("Interrupt handled");
    }
    return 0;
}
```

**Output**

```text
Interrupt handled
```

## The kill() Function

POSIX provides `kill()` to send a signal to a process or process group. Its declaration is in `<signal.h>`. The example sends a signal to its own process ID.

```c
int kill(pid_t pid, int sig);
```

```c
#define _POSIX_C_SOURCE 200809L
#include <signal.h>
#include <stdio.h>
#include <unistd.h>

volatile sig_atomic_t received = 0;

void handle_interrupt(int sig) {
    (void)sig;
    received = 1;
}

int main(void) {
    if (signal(SIGINT, handle_interrupt) == SIG_ERR) {
        return 1;
    }

    if (kill(getpid(), SIGINT) == -1) {
        perror("kill");
        return 1;
    }
    if (received) {
        puts("Received signal");
    }
    return 0;
}
```

## Signal Types

The standard C signals and additional POSIX signals are listed below. Default actions can depend on the system.

| Signal | Description | Typical default action |
| --- | --- | --- |
| `SIGABRT` | Abnormal termination | Terminate, possibly with core dump |
| `SIGFPE` | Arithmetic fault | Terminate, possibly with core dump |
| `SIGILL` | Illegal instruction | Terminate, possibly with core dump |
| `SIGINT` | Terminal interrupt | Terminate |
| `SIGSEGV` | Invalid memory access | Terminate, possibly with core dump |
| `SIGTERM` | Termination request | Terminate |
| `SIGKILL` | Forced termination, POSIX | Terminate |
| `SIGBUS` | Bus error, POSIX | Terminate, possibly with core dump |
| `SIGQUIT` | Terminal quit, POSIX | Terminate, possibly with core dump |
| `SIGCHLD` | Child status change, POSIX | Ignore by default |
| `SIGCONT` | Continue a stopped process, POSIX | Continue |
| `SIGTSTP` | Terminal stop, POSIX | Stop |

> [!NOTE]
> Signal numbers are implementation-defined. Use the symbolic names. `SIGKILL` and `SIGSTOP` cannot be caught, blocked, or ignored on POSIX systems.
