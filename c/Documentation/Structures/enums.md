# Enumeration (or enum) in C

An enumeration (`enum`) is a user-defined data type that assigns meaningful names to a set of integer constants.

By default, the first enum constant has the value 0, and each subsequent constant is incremented by 1. Enums improve code readability and maintainability by replacing numeric values with descriptive names.

```c
enum calculate {
    SUM, DIFFERENCE, PRODUCT, QUOTIENT
};
```

Here, `SUM` is automatically assigned 0, `DIFFERENCE` is assigned 1, and so on. Enum names follow C identifier naming rules. Uppercase names are a common convention for easy identification.

Enum constants must be unique within the same scope. The following code produces a diagnostic because both enums define `PRODUCT` in the same scope.

```c
enum calculate {
    SUM, DIFFERENCE, PRODUCT, QUOTIENT
};

enum item {
    PRODUCT, SERVICE
};
```

> [!WARNING]
> Enumerators share the ordinary identifier namespace with other identifiers in their scope. Use distinct names when defining multiple enums in the same scope.

## Syntax

```c
enum enum_name {
    n1, n2, n3 /* ... */
};
```

Here, `n1`, `n2`, and `n3` are identifiers mapped to integer values. By default, `n1` is assigned 0, `n2` is assigned 1, and each subsequent name is assigned a value incremented by 1.

## Create enum Variables

After defining an enum, we can create variables of that type using its tag.

```c
enum enum_name v;
```

## Initialization

An enum variable can be initialized with a named constant. C also permits assignment of integer values subject to the type's representable range and conversion rules.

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

**Output**

```text
1
3
```

Prefer the named constants when possible to preserve readability and clarify the intended value.

## Assign Values Manually

We can explicitly assign values to enum constants.

```c
enum enum_name {
    n1 = val1, n2 = val2, n3
};
```

It is not mandatory to assign every constant. The next name is automatically assigned the previous value plus 1. For example, `n3` becomes `val2 + 1`. Values can be assigned in any order and must be integer constant expressions.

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

**Output**

```text
3 2 3
```

In this program, `a` is assigned 3, `b` is assigned 2, and `c` is automatically assigned 3 because it increments the last value. Different enumerators may share a numeric value.

## Size of Enums

An enum definition does not allocate storage for an object. Storage is allocated for variables of the enum type. The representation is implementation-dependent, and the size may differ from that of `int`. Use `sizeof` to check.

```c
#include <stdio.h>

enum direction {
    EAST, NORTH, WEST, SOUTH
};

int main(void) {
    enum direction dir = NORTH;

    // Check the size of the enum variable
    printf("%zu bytes", sizeof(dir));
    return 0;
}
```

**Example output**

```text
4 bytes
```

> [!NOTE]
> The size of an enum variable depends on the implementation and compiler options.

## Enum and typedef

The `typedef` keyword can define an alias for an enum so that the type can be referred to without repeating the `enum` keyword.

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

**Output**

```text
1
```

Here, `Dirctn` is an alias for `enum direction`, simplifying variable declarations.

## Applications

- **State representation** — Enums represent states or modes in state machines, such as those used in games or process control systems.
- **Error codes** — Related error codes can be given meaningful names for easier debugging and maintenance.
- **Menu choices and user input** — Enums can represent menu options or values such as days of the week.
- **File permissions** — Enums can name permission values such as `READ`, `WRITE`, and `EXECUTE`. Bit flags can be used when permissions need to be combined.
