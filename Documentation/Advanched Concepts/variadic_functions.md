# Variadic Functions in C

A variadic function accepts a variable number of arguments after its fixed parameters.

## Syntax

```c
return_type name(fixed_arg, ...);
```

Use `<stdarg.h>` to access the extra arguments.

| Operation | Purpose |
| --- | --- |
| `va_list list;` | Declare the argument iterator |
| `va_start(list, fixed_arg);` | Initialize using the last named parameter in traditional C syntax |
| `va_arg(list, type)` | Retrieve the next argument |
| `va_end(list);` | Finish traversal |

> [!WARNING]
> Supply the correct promoted type and stay within the argument count. Reading an incompatible or missing argument can cause undefined behavior. `float` promotes to `double`.

## Sum integers

```c
#include <stdarg.h>
#include <stdio.h>

int getSum(int n, ...) {
    int sum = 0;
    va_list list;
    va_start(list, n);

    for (int i = 0; i < n; i++) {
        sum += va_arg(list, int);
    }

    va_end(list);
    return sum;
}

int main(void) {
    printf("1 + 2 = %d\n", getSum(2, 1, 2));
    printf("3 + 4 + 5 = %d\n", getSum(3, 3, 4, 5));
    printf("6 + 7 + 8 + 9 = %d\n", getSum(4, 6, 7, 8, 9));
    return 0;
}
```

## Mixed arguments

The example expects alternating `int` and `double` values.

```c
#include <stdio.h>
#include <stdarg.h>

void print(int n, ...) {
    va_list args;
    va_start(args, n);

    for (int i = 0; i < n; i++) {
        if (i % 2 == 0) {
            printf("Integer: %d\n", va_arg(args, int));
        } else {
            printf("Float: %.2f\n", va_arg(args, double));
        }
    }

    va_end(args);
}

int main(void) {
    print(4, 10, 3.14, 20, 2.71);
    return 0;
}
```

<!-- nav:start -->

---

**Step 40 of 45** · ⬅️ [Division by zero](../Miscellaneous/Error%20Handling/divide_by_zero.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Generic selection](generic_keyword.md) ➡️

<!-- nav:end -->
