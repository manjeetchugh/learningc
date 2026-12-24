# Variadic Functions in C

Variadic functions accept a variable number of arguments. They are useful when the number of arguments is not known in advance. A function can have fixed parameters followed by an ellipsis (`...`).

```c
#include <stdio.h>
#include <stdarg.h>

void print(int n, ...) {
    va_list args;
    va_start(args, n);

    for (int i = 0; i < n; i++) {
        printf("%d ", va_arg(args, int));
    }
    printf("\n");
    va_end(args);
}

int main(void) {
    print(3, 1, 2, 3);
    print(5, 1, 2, 3, 4, 5);
    return 0;
}
```

**Output**

```text
1 2 3
1 2 3 4 5
```

The first parameter `n` tells `print()` how many additional integers to retrieve.

## Syntax

```c
return_type name(fixed_arg, ...);
```

In traditional C declarations, at least one named parameter precedes the ellipsis. Include `<stdarg.h>` to access the variable arguments.

## Accessing Variable Arguments

### 1. Create a va_list

Declare a variable of type `va_list` to track argument retrieval.

```c
va_list list;
```

### 2. Initialize with va_start()

```c
va_start(list, fixed_arg);
```

In the traditional form, `fixed_arg` is the last named parameter before the ellipsis.

### 3. Retrieve Arguments with va_arg()

```c
va_arg(list, type);
```

Each call retrieves the next argument using its expected type. The function needs a way to determine the number and types of arguments, such as a count or format string.

> [!WARNING]
> Retrieving an argument with an incompatible type or reading beyond the supplied arguments can cause undefined behavior. Default argument promotions apply, including promotion of `float` to `double`.

### 4. Clean Up with va_end()

```c
va_end(list);
```

Call `va_end()` after processing the arguments initialized with `va_start()`.

## Examples of Variadic Functions

### Find the Sum of Given Numbers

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

**Output**

```text
1 + 2 = 3
3 + 4 + 5 = 12
6 + 7 + 8 + 9 = 30
```

### Variadic Function with Mixed Arguments

This example expects alternating integers and doubles, beginning with an integer.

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

**Output**

```text
Integer: 10
Float: 3.14
Integer: 20
Float: 2.71
```
