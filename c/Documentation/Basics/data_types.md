# Data Types in C

Types determine representation and permitted operations. Sizes depend on the implementation except that `sizeof(char)` is 1.

| Type | Purpose | Typical size |
| --- | --- | --- |
| `char` | Character or small integer | 1 byte |
| `int` | Integer | 4 bytes |
| `float` | Floating point | 4 bytes |
| `double` | Floating point, at least as precise as `float` | 8 bytes |
| `void` | No value | — |

```c
#include <stdio.h>

int main(void)
{
    int age = 20;
    char grade = 'A';
    float price = 12.5f;
    double pi = 3.141592;

    printf("%d\n", age);
    printf("%c\n", grade);
    printf("%f\n", price);
    printf("%f\n", pi);

    return 0;
}
```

## Derived types

| Type | Meaning |
| --- | --- |
| Array | Contiguous elements of one type |
| Pointer | Address of an object or function |
| Function | Return and parameter types |

```text
20
A
12.500000
3.141592
```

```c
#include <stdio.h>

int main(void)
{
    int arr[5] = {10, 20, 30, 40, 50};

    printf("First element: %d\n", arr[0]);
    printf("Third element: %d\n", arr[2]);
    printf("Number of elements: %zu\n",
           sizeof(arr) / sizeof(arr[0]));

    return 0;
}
```

## Structures, unions and enums

| Type | Meaning |
| --- | --- |
| `struct` | Groups members with separate storage |
| `union` | Members share storage |
| `enum` | Named integer constants |
| `typedef` | Alias for an existing type |

```text
Value of x: 10
Value using pointer: 10
Updated value of x: 25
```

```c
printf("Address of x: %p\n", (void *)&x);
```

```c
#include <stdio.h>

int add(int a, int b)
{
    return a + b;
}

int main(void)
{
    printf("Sum: %d\n", add(10, 20));

    return 0;
}
```

```text
Name: Riya
Age: 20
```

## Conversion

Implicit conversion happens in expressions and assignments. A cast requests an explicit conversion. Narrowing can lose information.

```c
enum Status
{
    FAILURE = 0,
    SUCCESS = 1,
    PENDING = 5
};
```

```c
#include <stdio.h>

typedef unsigned int uint;

int main(void)
{
    uint count = 100;

    printf("Count: %u\n", count);

    return 0;
}
```

<!-- nav:start -->

---

**Step 2 of 13** · ⬅️ [Basic Rules & Syntax](syntax.md) · 🏠 [All topics](../../README.md) · [Next: Variables](../Variables/variables.md) ➡️

<!-- nav:end -->

