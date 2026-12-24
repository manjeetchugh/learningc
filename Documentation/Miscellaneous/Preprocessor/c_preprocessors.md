# C Preprocessor

The preprocessor expands macros, includes headers and selects conditional code before compilation.

## Define and remove macros

```c
#define token replacement_text
#undef token
```

```c
#include <stdio.h>

#define LIMIT 5

int main(void) {
    for (int i = 0; i < LIMIT; i++) {
        printf("%d\n", i);
    }
    return 0;
}
```

A directive ends at the newline. A trailing semicolon becomes part of the replacement text.

```c
#include <stdio.h>

#define LIMIT 5
#undef LIMIT

int main(void) {
    /* LIMIT is no longer defined here. */
    return 0;
}
```

## Function-like macros

```c
#define MACRO_NAME(arg1, arg2) replacement_text
```

```c
#include <stdio.h>

#define AREA(l, b) ((l) * (b))

int main(void) {
    int a = 10, b = 5;
    printf("%d", AREA(a, b));
    return 0;
}
```

Parenthesize parameters and the full expression. Avoid arguments with side effects.

## Include files

```c
#include <file_name>
#include "filename"
```

Quotes typically search the source location first. Angle brackets use system search paths.

```c
#include <stdio.h>

int main(void) {
    printf("Hello World");
    return 0;
}
```

## Conditional compilation

```c
#if condition
    /* Code */
#elif other_condition
    /* Alternative code */
#else
    /* Default code */
#endif
```

```c
#include <stdio.h>

#define PI 3.14159

int main(void) {
#ifdef PI
    printf("PI is defined\n");
#elif defined(SQUARE)
    printf("Square is defined\n");
#else
#error "Neither PI nor SQUARE is defined"
#endif

#ifndef SQUARE
    printf("Square is not defined");
#else
    printf("Square is defined");
#endif

    return 0;
}
```

## Other directives

| Directive | Purpose |
| --- | --- |
| `#pragma` | Implementation instructions or standard pragmas |
| `#error` | Require a diagnostic |
| `#line` | Set presumed source line and optional filename |

```c
#error "Error message"
```

```c
#line 100 "generated.c"
```

Predefined macros include `__FILE__`, `__LINE__`, `__DATE__` and `__TIME__`.

<!-- nav:start -->

---

**Step 33 of 45** · ⬅️ [Time library](../Header%20Files/time_h.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Macros](macros.md) ➡️

<!-- nav:end -->
