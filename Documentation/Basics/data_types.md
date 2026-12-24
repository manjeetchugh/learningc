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

```c
#include <stdio.h>

int main(void)
{
    int x = 10;
    int *ptr = &x;

    printf("Value of x: %d\n", x);
    printf("Value using pointer: %d\n", *ptr);

    *ptr = 25;

    printf("Updated value of x: %d\n", x);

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

```c
#include <stdio.h>

struct Student
{
    char name[20];
    int age;
};

int main(void)
{
    struct Student s1 = {"Riya", 20};

    printf("Name: %s\n", s1.name);
    printf("Age: %d\n", s1.age);

    return 0;
}
```

```c
#include <stdio.h>

union Data
{
    int i;
    float f;
};

int main(void)
{
    union Data data;

    data.i = 10;
    printf("Integer: %d\n", data.i);

    data.f = 5.5f;
    printf("Float: %.1f\n", data.f);

    return 0;
}
```

```c
#include <stdio.h>

enum Day
{
    MON, TUE, WED, THU, FRI, SAT, SUN
};

int main(void)
{
    enum Day today = WED;

    printf("Day value: %d\n", today);

    return 0;
}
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

## Conversion

Implicit conversion happens in expressions and assignments. A cast requests an explicit conversion. Narrowing can lose information.

```c
#include <stdio.h>

int main() {
    int a = 5;
    float b = 2.5;

    float result = a + b;

    printf("%.2f", result);
    return 0;
}
```

```c
#include <stdio.h>

int main() {
    float a = 7.9;
    int b = (int)a;

    printf("%d", b);
    return 0;
}
```

<!-- nav:start -->

---

**Step 3 of 45** · ⬅️ [Basic rules and syntax](syntax.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Variables](../Variables/variables.md) ➡️

<!-- nav:end -->
