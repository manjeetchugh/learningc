# File Handling in C

File handling allows a C program to store and retrieve data from files. The standard I/O functions are declared in `<stdio.h>` and operate on streams represented by `FILE *`.

## Opening and Closing Files

Use `fopen()` to open a file and `fclose()` to close the stream.

```c
FILE *fp = fopen("data.txt", "r");
if (fp == NULL) {
    perror("data.txt");
    return 1;
}
fclose(fp);
```

> [!WARNING]
> Always check the result of `fopen()` before using the stream. Opening a file with `"w"` truncates an existing file.

## File Opening Modes

| Mode | Description |
| --- | --- |
| `r` | Open an existing file for reading |
| `w` | Open for writing, creating or truncating the file |
| `a` | Open for appending, creating the file if needed |
| `r+` | Open an existing file for reading and writing |
| `w+` | Open for reading and writing, creating or truncating the file |
| `a+` | Open for reading and appending, creating the file if needed |

Add `b` for binary mode, such as `"rb"` or `"wb"`.

## Writing to a Text File

`fputs()` writes a string to a stream. `fprintf()` writes formatted output.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "w");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    if (fputs("Hello, C!\n", fp) == EOF) {
        perror("fputs");
        fclose(fp);
        return 1;
    }
    if (fclose(fp) == EOF) {
        perror("fclose");
        return 1;
    }
    return 0;
}
```

## Reading a Text File

`fgets()` reads a line or part of a line into a character buffer. It stops at a newline, the buffer limit, or end of input.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    char line[128];
    while (fgets(line, sizeof line, fp) != NULL) {
        printf("%s", line);
    }
    int failed = ferror(fp);
    if (failed) {
        perror("fgets");
    }
    if (fclose(fp) == EOF) {
        perror("fclose");
        return 1;
    }
    return failed ? 1 : 0;
}
```

> [!NOTE]
> `fgets()` retains the newline when it fits in the buffer. Check `ferror()` to distinguish a read error from end of file.

## Appending to a File

Open a file with `"a"` to add data at the end.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "a");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    int result = fprintf(fp, "Value: %d\n", 42);
    int closed = fclose(fp);
    if (result < 0 || closed == EOF) {
        fprintf(stderr, "Could not write the file\n");
        return 1;
    }
    return 0;
}
```

## Binary File I/O

`fwrite()` and `fread()` transfer blocks of data. Their return values indicate the number of complete elements written or read.

```c
#include <stdio.h>

int main(void) {
    int values[] = {10, 20, 30};
    FILE *fp = fopen("values.bin", "wb");
    if (fp == NULL) {
        perror("values.bin");
        return 1;
    }

    size_t count = sizeof values / sizeof values[0];
    size_t written = fwrite(values, sizeof values[0], count, fp);
    int closed = fclose(fp);
    if (written != count || closed == EOF) {
        fprintf(stderr, "Could not write the file\n");
        return 1;
    }
    return 0;
}
```

> [!IMPORTANT]
> Raw binary representations of C objects can vary across systems. Define a portable file format when data must be exchanged between different platforms.

## File Positioning

`fseek()` changes the file position, `ftell()` reports the position, and `rewind()` returns it to the beginning. Check the return values of `fseek()` and `ftell()` for errors.

```c
if (fseek(fp, 0, SEEK_SET) != 0) {
    perror("fseek");
}
```

The positioning constants are `SEEK_SET`, `SEEK_CUR`, and `SEEK_END`. Text streams have restrictions on valid offsets.

## Common Functions

| Function | Purpose |
| --- | --- |
| `fopen()` | Open a stream |
| `fclose()` | Close a stream |
| `fgetc()` / `fputc()` | Read or write a character |
| `fgets()` / `fputs()` | Read or write a string |
| `fprintf()` / `fscanf()` | Formatted output or input |
| `fread()` / `fwrite()` | Read or write blocks |
| `fseek()` / `ftell()` | Set or report position |
| `feof()` / `ferror()` | Check end-of-file or error indicators |

> [!TIP]
> Drive read loops using the read function's return value. `feof()` becomes true only after a read attempts to pass the end of the file.
