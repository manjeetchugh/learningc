# Variables in C

A variable has a type and stores a value.

## Declare and initialize

```c
data_type variable_name;
```

```c
int age;
char grade;
float temperature;
double distance;
```

```c
int x, y, z;
```

## Names

- Start with a letter or underscore, followed by letters, digits or underscores.
- Names are case-sensitive and cannot be keywords.
- Avoid reserved underscore-prefixed names. Use descriptive names.

## Assignment

```c
int score;
score = 100;
```

```c
int score = 50;
score = 100;
```

> [!WARNING]
> Uninitialized automatic locals have indeterminate values. Assign before reading.

## Example

```c
#include <stdio.h>

int main(void) {
    int age = 20;
    float height = 1.75f;
    char grade = 'A';

    printf("Age: %d\n", age);
    printf("Height: %.2f\n", height);
    printf("Grade: %c\n", grade);

    return 0;
}
```

## Scope

| Scope | Visibility |
| --- | --- |
| File | From declaration to end of translation unit |
| Block | Within the block |
| Function prototype | Parameter names in a prototype |
| Function | Labels within a function |

```c
int global = 10;  // Global scope

int main(void) {
    int local = 20;  // Local scope

    {
        int local = 30;  // Shadows outer local
        printf("%d\n", local);  // 30
    }

    printf("%d\n", local);  // 20
    return 0;
}
```

In `printf`, use `%d` for `int`, `%c` for `char` and `%f` for floating arguments. In `scanf`, use `%f` for `float *` and `%lf` for `double *`.

<!-- nav:start -->

---

**Step 4 of 45** · ⬅️ [Data types](../Basics/data_types.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Constants](constants.md) ➡️

<!-- nav:end -->
