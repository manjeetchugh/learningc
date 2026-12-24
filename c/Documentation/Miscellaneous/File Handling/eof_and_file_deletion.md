# EOF, getc(), feof(), and File Deletion in C

When reading files in C, handle end-of-file conditions and input errors carefully. The `EOF` macro, `getc()`, and `feof()` support reliable file input. The `remove()` function deletes a file by its path.

## EOF (End of File)

`EOF` is an integer constant macro defined in `<stdio.h>`. Its value is negative and implementation-defined, commonly -1. Functions such as `getc()` and `fgetc()` return it when input reaches the end of a stream or a read error occurs.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    int ch;
    while ((ch = fgetc(fp)) != EOF) {
        putchar(ch);
    }

    int failed = ferror(fp);
    if (failed) {
        perror("fgetc");
    }
    if (fclose(fp) == EOF) {
        return 1;
    }
    return failed ? 1 : 0;
}
```

Store the result in an `int` so that character values can be distinguished from `EOF`.

**Syntax**

```c
if (ch == EOF) {
    /* Check the stream's end-of-file and error indicators. */
}
```

## getc() Function

`getc()` reads one character from a file stream. It returns the character as an `int` or `EOF` on end of file or error. It is declared in `<stdio.h>`.

```c
int getc(FILE *stream);
```

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    int ch;
    while ((ch = getc(fp)) != EOF) {
        printf("%c", ch);
    }

    int failed = ferror(fp);
    if (failed) {
        perror("getc");
    }
    if (fclose(fp) == EOF) {
        return 1;
    }
    return failed ? 1 : 0;
}
```

## feof() Function

`feof()` checks the end-of-file indicator for a stream. It returns a nonzero value when the indicator is set and zero otherwise.

```c
int feof(FILE *stream);
```

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    while (getc(fp) != EOF) {
        /* Read to the end of the stream. */
    }

    if (feof(fp)) {
        printf("End of file reached.\n");
    }
    if (ferror(fp)) {
        fprintf(stderr, "Unable to read the file.\n");
        fclose(fp);
        return 1;
    }

    fclose(fp);
    return 0;
}
```

**Example output**

```text
End of file reached.
```

### Why Use feof()?

`getc()` returns `EOF` for both end of file and read errors. After a read returns `EOF`, use `feof()` to check the end-of-file indicator and `ferror()` to check the error indicator.

> [!IMPORTANT]
> `feof()` returns nonzero, not necessarily `EOF`, when the end-of-file indicator is set. The indicator is set after a read attempts to go past the end. Drive read loops with the read function's return value.

```c
int ch = getc(fp);
if (ch == EOF) {
    if (feof(fp)) {
        printf("End of file\n");
    } else if (ferror(fp)) {
        fprintf(stderr, "Unable to read\n");
    }
} else {
    printf("Read character: %c\n", ch);
}
```

## Deleting a File in C

The standard library function `remove()` deletes a file identified by its path. It is declared in `<stdio.h>` and returns zero on success or a nonzero value on failure.

```c
int remove(const char *filename);
```

### Example

```c
#include <stdio.h>

int main(void) {
    const char *file = "file.txt";

    if (remove(file) == 0) {
        printf("File deleted successfully.\n");
        return 0;
    }

    printf("Error: Unable to delete the file.\n");
    return 1;
}
```

**Example output on success**

```text
File deleted successfully.
```

**Example output on failure**

```text
Error: Unable to delete the file.
```

> [!CAUTION]
> Removing a file may permanently delete its contents. Check the path and permissions before calling `remove()`. Behavior for an open file depends on the operating system, so close streams first for portability.
