# Strings in C

A C string is a character sequence terminated by `\0`, usually stored in a `char` array.

```c
char str[] = "Geeks";
```

```c
{'G', 'e', 'e', 'k', 's', '\0'}
```

## Access and update

Index from zero. Keep the terminator and stay within the array.

```c
#include <stdio.h>

int main(void) {
    char str[] = "Geeks";

    // Access the first character of the string
    printf("%c", str[0]);
    return 0;
}
```

```c
#include <stdio.h>

int main(void) {
    char str[] = "Geeks";

    // Update the first character of the string
    str[0] = 'R';
    printf("%c", str[0]);
    return 0;
}
```

## Length

`strlen()` returns `size_t`, excluding the terminator. Print it with `%zu`.

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char str[] = "Geeks";

    printf("%zu", strlen(str));
    return 0;
}
```

## Input

| Function | Behavior |
| --- | --- |
| `scanf("%s", ...)` | Stops at whitespace; specify a field width |
| `scanf()` with a scanset | Reads matching characters |
| `fgets()` | Reads at most the buffer size minus one; may retain newline |

```c
#include <stdio.h>

int main(void) {
    char str[6];

    // Read a string from the user
    if (scanf("%5s", str) != 1) {
        return 1;
    }

    // Print the string
    printf("%s", str);
    return 0;
}
```

```c
#include <stdio.h>

int main(void) {
    char str[20];

    // Read up to 19 characters, stopping at a newline
    if (scanf("%19[^\n]", str) != 1) {
        return 1;
    }

    // Printing the read string
    printf("%s", str);
    return 0;
}
```

```c
#include <stdio.h>

int main(void) {
    char str[20];

    // Read the string, including spaces
    if (fgets(str, sizeof str, stdin) == NULL) {
        return 1;
    }

    // Display the string
    printf("%s", str);
    return 0;
}
```

## Pass to a function

```c
#include <stdio.h>

void printStr(char str[]) {
    printf("%s", str);
}

int main(void) {
    char str[] = "GeeksforGeeks";

    // Passing a string to a function
    printStr(str);
    return 0;
}
```

Array parameters adjust to pointers. Pass the buffer capacity separately when modifying data.

## String literals

```c
#include <stdio.h>

int main(void) {
    // Pointer to a string literal
    const char *str = "Hello World";

    printf("%s\n", str);

    return 0;
}
```

Treat literals as read-only. Initialize a character array when you need a modifiable copy.

```c
const char *str = "Hello World";
```

<!-- nav:start -->

---

**Step 16 of 45** · ⬅️ [Multidimensional arrays](multidimensional_arrays.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: String functions](string_functions.md) ➡️

<!-- nav:end -->
