# Signals in C

A signal notifies a process or thread of an event. Ctrl+C typically sends `SIGINT`.

## Handle a signal

`signal(type, handler)` installs a handler returning `void` and taking an `int`. Check for `SIG_ERR`. Some POSIX signals cannot be caught or ignored.

```c
signal(type, handler);
```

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

> [!CAUTION]
> Handlers may run asynchronously. Use only permitted operations. The example sets a `volatile sig_atomic_t` flag and performs I/O in `main`.

## Send a signal

- `raise(sig)` signals the calling process or thread. Zero indicates success.
- POSIX `kill(pid, sig)` signals a process or process group.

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

## Signal reference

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
> Signal numbers vary. Use symbolic names. POSIX prohibits catching, blocking or ignoring `SIGKILL` and `SIGSTOP`.

<!-- nav:start -->

---

**Step 43 of 45** · ⬅️ [Multithreading](multithreading.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: POSIX file I/O](input_output_system_calls.md) ➡️

<!-- nav:end -->
