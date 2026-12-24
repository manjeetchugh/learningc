# POSIX File I/O

File descriptors identify open resources. Standard descriptors are 0 (input), 1 (output) and 2 (error). They may be redirected.

## Open and create

```c
int creat(const char *path, mode_t mode);
```

`creat()` truncates an existing file. Permissions are filtered by the process's creation mask.

```c
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main(void) {
    int fd = creat("newfile.txt", 0644);
    if (fd == -1) {
        perror("creat");
        return 1;
    }
    printf("File created. File descriptor: %d\n", fd);
    if (close(fd) == -1) {
        perror("close");
        return 1;
    }
    return 0;
}
```

```c
int open(const char *path, int flags, ...);
```

| Flag | Meaning |
| --- | --- |
| `O_RDONLY`, `O_WRONLY`, `O_RDWR` | Read, write or both |
| `O_CREAT` | Create if absent; supply a mode |
| `O_EXCL` | With `O_CREAT`, fail if present |
| `O_APPEND` | Write at end |
| `O_TRUNC` | Truncate on write access |
| `O_CLOEXEC` | Close on successful exec |
| `O_NONBLOCK` | Request nonblocking operation |
| `O_ASYNC` | Signal-driven I/O where supported |
| `O_TMPFILE` | Linux unnamed temporary file |

```c
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main(void) {
    int fd = open("foo.txt", O_RDONLY | O_CREAT, 0644);
    if (fd == -1) {
        perror("open");
        return 1;
    }
    printf("fd = %d\n", fd);
    if (close(fd) == -1) {
        perror("close");
        return 1;
    }
    return 0;
}
```

## Close

```c
int close(int fd);
```

Closing releases the descriptor. Its number may be reused; other references keep the open file description alive.

## Read and write

```c
ssize_t read(int fd, void *buf, size_t count);
```

`read()` returns bytes read, 0 at regular-file EOF or -1 on error. Reads may be short; never exceed buffer capacity.

```c
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main(void) {
    int fd = open("foo.txt", O_RDONLY);
    if (fd == -1) {
        perror("open");
        return 1;
    }

    char buf[11];
    ssize_t n = read(fd, buf, sizeof buf - 1);
    if (n == -1) {
        perror("read");
        close(fd);
        return 1;
    }

    buf[n] = '\0';
    printf("Read %zd bytes: %s\n", n, buf);
    if (close(fd) == -1) {
        perror("close");
        return 1;
    }
    return 0;
}
```

```c
ssize_t write(int fd, const void *buf, size_t count);
```

`write()` returns bytes written or -1 on error. Handle partial writes and `EINTR`.

```c
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

int main(void) {
    int fd = open("foo.txt", O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (fd == -1) {
        perror("open");
        return 1;
    }

    const char *message = "hello geeks\n";
    size_t length = strlen(message);
    size_t done = 0;
    while (done < length) {
        ssize_t n = write(fd, message + done, length - done);
        if (n == -1 && errno == EINTR) {
            continue;
        }
        if (n <= 0) {
            fprintf(stderr, "Write failed\n");
            close(fd);
            return 1;
        }
        done += (size_t)n;
    }

    if (close(fd) == -1) {
        perror("close");
        return 1;
    }
    printf("Wrote %zu bytes\n", done);
    return 0;
}
```

## Independent offsets

Separate `open()` calls normally have independent offsets, even for the same file.

```c
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main(void) {
    int a = open("sample.txt", O_RDONLY);
    if (a == -1) {
        perror("open");
        return 1;
    }
    int b = open("sample.txt", O_RDONLY);
    if (b == -1) {
        perror("open");
        close(a);
        return 1;
    }

    char first, second;
    int ok = read(a, &first, 1) == 1 && read(b, &second, 1) == 1;
    if (ok) {
        printf("c = %c\n", second);
    }
    close(a);
    close(b);
    return ok ? 0 : 1;
}
```

```c
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

int main(void) {
    int a = open("foobar.txt", O_RDWR | O_CREAT | O_TRUNC, 0644);
    if (a == -1) {
        perror("open");
        return 1;
    }
    int b = open("foobar.txt", O_RDONLY);
    if (b == -1) {
        perror("open");
        close(a);
        return 1;
    }

    const char *message = "hello world";
    size_t length = strlen(message);
    ssize_t written = write(a, message, length);
    char buf[12];
    ssize_t n = written == (ssize_t)length ? read(b, buf, sizeof buf - 1) : -1;
    if (n > 0) {
        buf[n] = '\0';
        printf("%s\n", buf);
    }
    close(a);
    close(b);
    return n > 0 ? 0 : 1;
}
```

<!-- nav:start -->

---

**Step 44 of 45** · ⬅️ [Signals](signals.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Socket programming](socket_programming.md) ➡️

<!-- nav:end -->
