# Header Files in C

Headers share declarations, types and macros across source files.

## Include syntax

```c
#include <filename.h>
#include "filename.h"
```

Angle brackets search system locations. Quotes typically search the source file's location first.

## Standard headers

| Header | Description |
| --- | --- |
| `<assert.h>` | Diagnostic checks using `assert` |
| `<errno.h>` | Error codes and the `errno` macro |
| `<float.h>` | Properties and limits of floating-point types |
| `<math.h>` | Mathematical functions such as `sqrt()`, `log2()`, and `pow()` |
| `<setjmp.h>` | Nonlocal control transfer with `setjmp` and `longjmp()` |
| `<signal.h>` | Signal handling with `signal()` and `raise()` |
| `<stdarg.h>` | Variable argument access with `va_start` and `va_arg` |
| `<ctype.h>` | Character classification and case conversion |
| `<stdio.h>` | Input and output, including `printf()`, `scanf()`, and `perror()` |
| `<stdlib.h>` | Utilities such as `malloc()`, `realloc()`, and `exit()` |
| `<string.h>` | String operations such as `strlen()`, `strcmp()`, and `strcpy()` |
| `<limits.h>` | Integer type limits such as `INT_MAX` and `UCHAR_MAX` |
| `<time.h>` | Calendar time, processor time, and formatting |
| `<stddef.h>` | Common definitions such as `size_t` and `ptrdiff_t` |
| `<locale.h>` | Locale settings and conventions |

```c
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    char s1[] = "12345";
    char s2[10] = "Geeks";
    char s3[] = "ForGeeks";

    double result = pow(9, 3);
    printf("Using math.h, The value is: %.0f\n", result);

    long value = atol(s1);
    printf("Using stdlib.h, the string to long int: %ld\n", value);

    strcpy(s2, s3);
    printf("Using string.h, the strings s2 and s3: %s %s\n", s2, s3);
    return 0;
}
```

> [!NOTE]
> Some toolchains require `-lm` for math functions.

## Non-standard headers

`<conio.h>` depends on the implementation. `<gtk/gtk.h>` requires GTK.

```c
#include <stdio.h>
#include <conio.h>

void displayMessage(void) {
    printf("Hello! Geek\n");
}

int main(void) {
    printf("Press any key to print message\n");
    getch();
    displayMessage();
    return 0;
}
```

## Custom headers

Use an include guard and place definitions in a source file.

```c
#ifndef MATH_UTILS_H
#define MATH_UTILS_H

int add(int a, int b);
int subtract(int a, int b);
int multiply(int a, int b);

#endif
```

Include with `#include "math_utils.h"`.

<!-- nav:start -->

---

**Step 31 of 45** · ⬅️ [EOF and file deletion](../File%20Handling/eof_and_file_deletion.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Time library](time_h.md) ➡️

<!-- nav:end -->
