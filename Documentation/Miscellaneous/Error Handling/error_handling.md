# Error Handling in C

Check return values and status codes. C has no built-in try/catch.

## errno

`<errno.h>` defines `errno`. Inspect it only when the function's documented result indicates an error. Codes and messages vary by system.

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

## Check conditions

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

## Report errors

| Function | Purpose |
| --- | --- |
| `perror()` | Print a message and the current `errno` description to stderr |
| `strerror()` | Return a description of an error code |
| `ferror()` | Test the stream error indicator |
| `feof()` | Test the end-of-file indicator after a read |
| `clearerr()` | Clear stream error and EOF indicators |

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

> [!IMPORTANT]
> Check the read result first, then use `feof()` and `ferror()` to distinguish EOF from failure. `clearerr()` does not fix the cause or reposition the stream.

## Exit status

`exit()` terminates the program. Use `EXIT_SUCCESS` or `EXIT_FAILURE` from `<stdlib.h>`.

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

## Validate inputs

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

<!-- nav:start -->

---

**Step 37 of 45** · ⬅️ [Linkage](../Linkage/internal_and_external_linkage.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Cleanup with goto](goto_exception_handling.md) ➡️

<!-- nav:end -->
