# Enums in C

An `enum` gives names to integer constants.

## Declare and use

```c
enum enum_name {
    n1, n2, n3 /* ... */
};
```

```c
#include <stdio.h>

enum direction {
    EAST, NORTH, WEST, SOUTH
};

int main(void) {
    // Create an enum variable
    enum direction dir = NORTH;
    printf("%d\n", (int)dir);

    // Assign an integer value
    dir = 3;
    printf("%d", (int)dir);
    return 0;
}
```

Values start at zero and increment by one unless explicitly assigned.

## Explicit values

```c
enum enum_name {
    n1 = val1, n2 = val2, n3
};
```

```c
#include <stdio.h>

enum enm {
    a = 3, b = 2, c
};

int main(void) {
    enum enm v1 = a;
    enum enm v2 = b;
    enum enm v3 = c;
    printf("%d %d %d", (int)v1, (int)v2, (int)v3);
    return 0;
}
```

## Type alias

```c
#include <stdio.h>

typedef enum direction {
    EAST, NORTH, WEST, SOUTH
} Dirctn;

int main(void) {
    Dirctn dir = NORTH;
    printf("%d", (int)dir);
    return 0;
}
```

The enum's compatible integer type and size depend on the implementation.

<!-- nav:start -->

---

**Step 24 of 45** · ⬅️ [Unions](unions.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Memory layout](../Miscellaneous/Memory%20Management/memory_layout.md) ➡️

<!-- nav:end -->
