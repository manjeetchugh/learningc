# _Generic in C

C11's `_Generic` selects an expression by the controlling expression's type.

```c
_Generic(expression,
    int: int_expression,
    double: double_expression,
    default: fallback_expression)
```

The controlling expression is not evaluated. Only the selected expression is evaluated. `default` is optional if a matching type is guaranteed.

## Type selection in macros

```c
#include <stdio.h>

#define type_name(x) _Generic((x), \
    char *: "String", \
    int: "Integer", \
    long: "Long Integer", \
    default: "Others")

int main(void) {
    printf("%s\n", type_name("A"));
    printf("%s\n", type_name(5));
    printf("%s\n", type_name(5.12));
    return 0;
}
```

Output `String`, `Integer`, `Others` on separate lines. Select a function designator instead of a string to dispatch to typed functions.

Each association must have a distinct compatible type. Keep selections simple for readable diagnostics and maintenance.

<!-- nav:start -->

---

**Step 41 of 45** · ⬅️ [Variadic functions](variadic_functions.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Multithreading](multithreading.md) ➡️

<!-- nav:end -->
