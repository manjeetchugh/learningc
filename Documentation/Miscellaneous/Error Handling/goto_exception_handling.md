# Error Cleanup with goto in C

C has no built-in try/catch. Use a shared cleanup label when several failures must release the same resources.

```c
goto label;

/* Statements skipped by the jump */

label:
    /* Statements executed after the jump */
```

## Validation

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

## File cleanup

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

> [!IMPORTANT]
> Labels belong to the same function. Initialize resources before jumps that may reach cleanup. Check `ferror()` after a failed read; an empty file also returns no data.

Prefer direct returns for simple failures. `setjmp()` and `longjmp()` transfer control across functions and require care with cleanup and variable state.

<!-- nav:start -->

---

**Step 38 of 45** · ⬅️ [Error handling](error_handling.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Division by zero](divide_by_zero.md) ➡️

<!-- nav:end -->
