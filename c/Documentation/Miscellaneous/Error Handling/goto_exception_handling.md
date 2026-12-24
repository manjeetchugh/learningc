# Using goto for Exception Handling in C

C programs can encounter runtime errors and abnormal conditions. C has no built-in try/catch mechanism. The `goto` statement can transfer control to a label within the same function, which can be useful for handling errors and cleaning up resources.

## Syntax

```c
goto label;

/* Statements skipped by the jump */

label:
    /* Statements executed after the jump */
```

## Why Use goto for Error Handling?

A labeled cleanup path can help with

- Releasing allocated resources.
- Breaking out of nested loops or blocks.
- Handling errors through a single exit path.

## Simulating an Error Handler

The following example jumps to an error label when division by zero would occur.

```c
#include <stdio.h>

int main(void) {
    int numerator = 10;
    int denominator = 0;

    if (denominator == 0) {
        goto error;
    }

    printf("%d\n", numerator / denominator);
    return 0;

error:
    fprintf(stderr, "Exception: Division by zero is not allowed!\n");
    return 1;
}
```

**Output**

```text
Exception: Division by zero is not allowed!
```

## Handling Errors in File Processing

A cleanup label can release an open file when an operation fails.

```c
#include <stdio.h>

int main(void) {
    FILE *file = NULL;
    int status = 1;
    char buffer[100];

    file = fopen("example.txt", "r");
    if (file == NULL) {
        perror("Error opening file");
        goto cleanup;
    }

    size_t count = fread(buffer, 1, sizeof buffer, file);
    if (ferror(file)) {
        fprintf(stderr, "Error reading file\n");
        goto cleanup;
    }

    /* Process the count bytes read into buffer. */
    printf("Successfully read %zu bytes\n", count);
    status = 0;

cleanup:
    if (file != NULL && fclose(file) == EOF) {
        perror("Closing file");
        status = 1;
    }
    return status;
}
```

If `example.txt` cannot be opened, the program reports the error and follows the cleanup path. A zero-byte read can also mean the file is empty, so check `ferror()` for a read error.

> [!IMPORTANT]
> A `goto` label must be in the same function. Initialize resource variables before any jump that could reach their cleanup code.

## Limitations of goto in Exception Handling

- Overuse can make control flow difficult to follow, especially in large programs.
- Unstructured jumps can introduce bugs and make maintenance harder.
- Returning error codes can be simpler when cleanup is minimal.
- `setjmp()` and `longjmp()` provide nonlocal control transfer in C, but require care with resource cleanup and variable state.

> [!TIP]
> Use a small, clearly named cleanup path when several failure cases need to release the same resources.
