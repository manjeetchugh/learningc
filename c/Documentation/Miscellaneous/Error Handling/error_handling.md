# Error Handling in C

C handles errors through return values, status codes, and facilities such as `errno`. The language has no built-in try/catch exception mechanism.

## errno

`errno` is a macro declared in `<errno.h>` that can hold an error code set by a library function. Check the function's return value first, then examine `errno` when its documentation indicates it is meaningful.

```c
#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *fp = fopen("missing.txt", "r");
    if (fp == NULL) {
        int error = errno;
        fprintf(stderr, "Error code: %d\n", error);
        fprintf(stderr, "Error: %s\n", strerror(error));
        return 1;
    }
    fclose(fp);
    return 0;
}
```

**Example output**

```text
Error code: 2
Error: No such file or directory
```

> [!NOTE]
> Error numbers and messages vary by implementation. Use symbolic names such as `ENOENT`, `EACCES`, `EINTR`, `EIO`, and `ENOMEM` where available.

## Handling Errors with if-else

Check return values before continuing with an operation.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        fprintf(stderr, "File opening error\n");
        return 1;
    } else {
        printf("File opened successfully\n");
    }
    fclose(fp);
    return 0;
}
```

**Syntax**

```c
if (condition) {
    /* Error handling */
} else {
    /* Normal execution */
}
```

## perror()

`perror()` prints a supplied message and the description of the current `errno` value to standard error.

```c
void perror(const char *message);
```

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("missing.txt", "r");
    if (fp == NULL) {
        perror("Opening file");
        return 1;
    }
    fclose(fp);
    return 0;
}
```

## strerror()

`strerror()` returns a pointer to a textual description of an error code.

```c
#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    FILE *fp = fopen("missing.txt", "r");
    if (fp == NULL) {
        int error = errno;
        fprintf(stderr, "Error %d: %s\n", error, strerror(error));
        return 1;
    }
    fclose(fp);
    return 0;
}
```

## ferror()

`ferror()` returns a nonzero value if the stream's error indicator is set. Check the I/O function's return value as well.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "w");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    int result = fputs("Hello!\n", fp);
    int failed = ferror(fp);
    int closed = fclose(fp);
    if (result == EOF || failed || closed == EOF) {
        fprintf(stderr, "Write failed\n");
        return 1;
    }
    printf("Data written successfully.\n");
    return 0;
}
```

## feof()

`feof()` checks whether a read has encountered the end of a file. It returns nonzero when the end-of-file indicator is set.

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
        fprintf(stderr, "Read failed\n");
    } else if (feof(fp)) {
        printf("\nEnd of file reached.\n");
    }
    fclose(fp);
    return failed ? 1 : 0;
}
```

> [!IMPORTANT]
> Read functions signal EOF first. Check `feof()` and `ferror()` afterward to distinguish end of file from an error.

## clearerr()

`clearerr()` clears the error and end-of-file indicators on a stream. It does not repair the underlying cause or reposition the stream.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    while (fgetc(fp) != EOF) {
    }
    if (feof(fp)) {
        printf("EOF encountered\n");
    }
    clearerr(fp);
    if (!feof(fp)) {
        printf("EOF indicator cleared\n");
    }
    fclose(fp);
    return 0;
}
```

## Exit Status

The `exit()` function terminates the program with a status. `EXIT_SUCCESS` and `EXIT_FAILURE` are defined in `<stdlib.h>`.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    FILE *fp = fopen("data.txt", "rb");
    if (fp == NULL) {
        perror("Opening file");
        exit(EXIT_FAILURE);
    }

    fclose(fp);
    exit(EXIT_SUCCESS);
}
```

## Validating Conditions

Check conditions such as zero divisors, invalid input, and array bounds before performing operations.

```c
#include <stdio.h>

int main(void) {
    int num1 = 10, num2 = 0;
    if (num2 == 0) {
        printf("Error: Division by zero is not allowed\n");
        return 1;
    }
    printf("Result: %d\n", num1 / num2);
    return 0;
}
```

**Output**

```text
Error: Division by zero is not allowed
```
