# Functions in C

Functions group reusable operations. They accept parameters and optionally return a value.

## Declare, define, call

A prototype specifies the return type and parameter types. A definition also provides the body. Define or declare the function before calling it so the compiler can check types.

```c
int add(int a, int b);
```

```c
int add(int a, int b) {
    return a + b;
}
```

```c
int result = add(5, 3);
```

A definition before the first call also serves as a declaration.

## Parameters and arguments

Parameters are variables in the function definition. Arguments are the values supplied by the caller. C passes arguments by value. Pass a pointer to modify the caller's object.

```c
int add(int a, int b) {  // a and b are parameters
    return a + b;
}

int result = add(10, 20);  // 10 and 20 are arguments
```

## Function forms

| Parameters | Return | Example |
| --- | --- | --- |
| None | None | `void greet(void)` |
| Present | None | `void displaySum(int a, int b)` |
| None | Value | `int getNumber(void)` |
| Present | Value | `int multiply(int a, int b)` |

### No parameters or return value

```c
#include <stdio.h>

void greet(void) {
    printf("Hello, World!\n");
}

int main(void) {
    greet();

    return 0;
}
```

### Parameters, no return value

```c
#include <stdio.h>

void displaySum(int a, int b) {
    printf("Sum = %d\n", a + b);
}

int main(void) {
    displaySum(5, 3);

    return 0;
}
```

### Return value, no parameters

```c
#include <stdio.h>

int getNumber(void) {
    return 10;
}

int main(void) {
    int number = getNumber();

    printf("Number = %d\n", number);

    return 0;
}
```

### Parameters and return value

```c
#include <stdio.h>

int multiply(int a, int b) {
    return a * b;
}

int main(void) {
    int result = multiply(4, 5);

    printf("Product = %d\n", result);

    return 0;
}
```

## Library functions

Include the declaring header.

| Function | Header |
| --- | --- |
| `printf`, `scanf` | `<stdio.h>` |
| `sqrt` | `<math.h>` |
| `strlen` | `<string.h>` |

## Local lifetimes

Automatic local variables and parameters cease to exist when the function returns. Do not return pointers to automatic locals.

<!-- nav:start -->

---

**Step 9 of 45** · ⬅️ [Loops](../Conditonal%20Statements/loops.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Parameter passing](parameters.md) ➡️

<!-- nav:end -->
