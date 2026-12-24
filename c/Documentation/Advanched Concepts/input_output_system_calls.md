# Input-Output System Calls

System calls are the interface through which a program requests services from the operating system kernel. On POSIX systems, file I/O functions such as `open()`, `read()`, and `write()` provide access to file descriptors.

## File Descriptors

A file descriptor is a nonnegative integer identifying an open resource in a process. The operating system maintains a descriptor table that refers to open file descriptions. An open file description can hold a file offset and status flags.

The standard descriptors are commonly available when a process starts.

| Descriptor | Stream | Purpose |
| --- | --- | --- |
| 0 | Standard input | Input from a terminal, file, or pipe |
| 1 | Standard output | Normal program output |
| 2 | Standard error | Diagnostic output |

These streams can be redirected. They do not necessarily refer to a terminal.

## 1. creat()

`creat()` creates a file or opens an existing file for writing and truncates it. It is declared in `<fcntl.h>`.

```c
int creat(const char *path, mode_t mode);
```

The mode specifies requested permissions, subject to the process's file creation mask. The function returns a descriptor on success or -1 on failure.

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

**Example output**

```text
File created. File descriptor: 3
```

> [!CAUTION]
> `creat()` truncates an existing file. The returned descriptor may differ from 3.

## 2. open()

`open()` opens a file for reading, writing, or both. It can also create a file. Its declaration and flags are in `<fcntl.h>`.

```c
int open(const char *path, int flags, ...);
```

Supply a mode argument when using `O_CREAT` or another flag that requires one.

| Flag | Description |
| --- | --- |
| `O_RDONLY` | Open for reading |
| `O_WRONLY` | Open for writing |
| `O_RDWR` | Open for reading and writing |
| `O_CREAT` | Create the file if it does not exist |
| `O_EXCL` | With `O_CREAT`, fail if the file already exists |
| `O_APPEND` | Write at the end of the file |
| `O_TRUNC` | Truncate an existing file when appropriate |
| `O_CLOEXEC` | Close the descriptor on a successful exec |
| `O_NONBLOCK` | Request nonblocking operation |
| `O_ASYNC` | Request signal-driven I/O where supported |
| `O_TMPFILE` | Linux-specific unnamed temporary file |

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

On success the kernel returns an available descriptor referring to an open file description. Relative paths are resolved from the current working directory.

## 3. close()

`close()`, declared in `<unistd.h>`, releases a descriptor. It returns 0 on success and -1 on error. The underlying open file description remains while other references exist.

```c
int close(int fd);
```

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
    printf("Opened fd = %d\n", fd);
    if (close(fd) == -1) {
        perror("close");
        return 1;
    }

    fd = open("baz.txt", O_RDONLY);
    if (fd == -1) {
        perror("open");
        return 1;
    }
    printf("Reused fd = %d\n", fd);
    if (close(fd) == -1) {
        perror("close");
        return 1;
    }
    return 0;
}
```

An available descriptor number may be reused after closing it.

## 4. read()

`read()` reads up to the requested number of bytes into a buffer. It returns the number of bytes read, 0 at end of file for a regular file, or -1 on error.

```c
ssize_t read(int fd, void *buf, size_t count);
```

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

> [!IMPORTANT]
> A read can return fewer bytes than requested. Keep the requested size within the buffer's capacity. An interrupted call may return -1 with `errno` set to `EINTR`.

### Independent File Positions

Two separate calls to `open()` normally create independent open file descriptions. If `sample.txt` contains `foobar`, reading one byte from each descriptor reads `f` both times.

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

**Example output**

```text
c = f
```

## 5. write()

`write()` writes up to `count` bytes from a buffer to a descriptor opened for writing.

```c
ssize_t write(int fd, const void *buf, size_t count);
```

It returns the number of bytes written or -1 on error. A successful write may be partial. If interrupted before writing any bytes, it can fail with `EINTR`; after a partial write, it returns the number written.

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

> [!WARNING]
> `O_TRUNC` removes the previous contents of an existing file when opened for writing.

### Reading Through a Second Descriptor

If two descriptors are opened separately for the same file, writing through the first does not advance the second descriptor's offset. The second descriptor can read the newly written bytes from its own starting position.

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

**Example output**

```text
hello world
```
