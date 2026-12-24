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

```text
1
3
```

```c
enum enum_name {
    n1 = val1, n2 = val2, n3
};
```

## Type alias

```text
3 2 3
```

The enum's compatible integer type and size depend on the implementation.
