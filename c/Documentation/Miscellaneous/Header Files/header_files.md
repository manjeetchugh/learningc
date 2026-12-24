# Header Files in C

A header file in C commonly uses the `.h` extension and contains declarations of functions, macros, constants, and types. The `#include` directive makes standard library declarations and user-defined interfaces available to a source file.

Headers promote reuse by sharing declarations across multiple source files.

```c
#include <stdio.h>

int main(void) {
    printf("Hello");
    return 0;
}
```

**Output**

```text
Hello
```

The `stdio.h` header declares standard input and output functions such as `printf()`.

## Include Header Files

```c
#include <filename.h>
#include "filename.h"
```

The angle-bracket form searches implementation-defined system locations. The quoted form typically searches a location associated with the source file first, then the system locations.

## Types of C Header Files

### 1. Standard Header Files

Standard headers are specified by ISO C and provide declarations, macros, and types for common operations.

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

**Output**

```text
Using math.h, The value is: 729
Using stdlib.h, the string to long int: 12345
Using string.h, the strings s2 and s3: ForGeeks ForGeeks
```

> [!NOTE]
> Some toolchains require linking the math library with `-lm`.

### 2. Non-Standard Header Files

Non-standard headers are provided by libraries, compiler vendors, or programmers. They may need to be installed separately.

| Header | Description |
| --- | --- |
| `<conio.h>` | Console functions such as `getch()` on some implementations |
| `<gtk/gtk.h>` | GTK graphical user interface library |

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

> [!WARNING]
> `conio.h` and `getch()` are not part of ISO C. This example requires an implementation that provides them.

## Create Your Own Header File in C

A user-defined header can hold reusable function declarations, macros, and type definitions. Separating declarations from implementations helps organize code.

For example, a `math_utils.h` header can declare the following functions.

```c
#ifndef MATH_UTILS_H
#define MATH_UTILS_H

int add(int a, int b);
int subtract(int a, int b);
int multiply(int a, int b);

#endif
```

Include the header with `#include "math_utils.h"` and provide the function definitions in a source file.
