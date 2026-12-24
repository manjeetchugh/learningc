# Macros and Their Types in C

Macros are substitutions performed by the C preprocessor before compilation. They are commonly used to define constants and reusable code snippets.

Macros can improve readability and reuse. Function-like macros expand without a function call, although their performance depends on the resulting code.

```c
#include <stdio.h>

#define LIMIT 5

int main(void) {
    printf("LIMIT: %d", LIMIT);
    return 0;
}
```

**Output**

```text
LIMIT: 5
```

## Explanation

The `#define` directive creates a macro named `LIMIT` with replacement text `5`. The preprocessor replaces `LIMIT` with `5` before compilation.

**Syntax**

```c
#define MACRO_NAME value
```

`MACRO_NAME` is the macro name and `value` is its replacement text. Uppercase names are a convention that makes macros easy to recognize.

## Types and Forms of Macros in C

C has object-like and function-like macros. Object-like macros can also be chained or written across multiple lines.

### 1. Object-Like Macros

Object-like macros replace a name with a value or expression. They are commonly used for constants.

```c
#include <stdio.h>

#define DATE 31

int main(void) {
    printf("Lockdown will be extended upto %d-MAY-2020", DATE);
    return 0;
}
```

**Output**

```text
Lockdown will be extended upto 31-MAY-2020
```

The preprocessor replaces `DATE` with `31`, which `printf()` prints as part of the message.

### 2. Chained Macros

A macro can expand to another macro name. The preprocessor rescans the replacement text for further macro expansion.

```c
#include <stdio.h>

#define INSTAGRAM FOLLOWERS
#define FOLLOWERS 138

int main(void) {
    printf("%dK followers on Instagram", INSTAGRAM);
    return 0;
}
```

**Output**

```text
138K followers on Instagram
```

`INSTAGRAM` expands to `FOLLOWERS`, which expands to `138`. The `K` in the format string is printed as text.

### 3. Multi-Line Macros

A macro can span multiple physical lines using a backslash immediately before each newline that continues the directive.

```c
#include <stdio.h>

#define ELE 1, \
            2, \
            3

int main(void) {
    int arr[] = {ELE};
    for (int i = 0; i < 3; i++) {
        printf("%d  ", arr[i]);
    }
    return 0;
}
```

**Output**

```text
1  2  3
```

The preprocessor expands `ELE` so the array initializer becomes `{1, 2, 3}`.

### 4. Function-Like Macros

Function-like macros accept parameters and expand when the name is followed by a parenthesized argument list.

```c
#include <stdio.h>

#define min(a, b) (((a) < (b)) ? (a) : (b))

int main(void) {
    int a = 18, b = 76;
    printf("Minimum: %d", min(a, b));
    return 0;
}
```

**Output**

```text
Minimum: 18
```

The `min(a, b)` macro uses the conditional operator to compare the two values and return the smaller one.

> [!CAUTION]
> Function-like macros can evaluate an argument more than once. Avoid passing expressions with side effects such as `min(i++, j++)`. An inline function can be a safer alternative.
