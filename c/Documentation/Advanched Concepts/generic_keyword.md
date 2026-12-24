# _Generic Keyword in C

The `_Generic` selection in C chooses an expression based on the type of a controlling expression. Introduced in C11, it can be combined with macros to select type-specific operations.

```c
#include <stdio.h>

int main(void) {
    printf("%d\n", _Generic(1.0L, float: 1, double: 2,
                            long double: 3, default: 0));
    printf("%d\n", _Generic(1L, float: 1, double: 2,
                            long double: 3, default: 0));
    printf("%d\n", _Generic(1.0L, float: 1, double: 2,
                            long double: 3));
    return 0;
}
```

**Output**

```text
3
0
3
```

## Syntax

```c
_Generic(expression,
    type_1: expression_1,
    type_2: expression_2,
    default: default_expression
)
```

- `expression` is the controlling expression whose type determines the selection.
- Each type association specifies a type and a corresponding expression.
- The optional `default` association is selected if no type matches.

The controlling expression is not evaluated. Only the selected expression is evaluated when the generic selection is evaluated.

## _Generic in Macros

A macro can use `_Generic` to select an expression according to an argument's type.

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

**Output**

```text
String
Integer
Others
```

This technique can imitate some aspects of function overloading by choosing different expressions or functions at compile time.

## Advantages

- Provides compile-time type selection.
- Supports reusable macros that select type-specific operations.
- Can improve type safety when used with appropriately typed functions.

## Disadvantages

- Complex selections and macros can be difficult to read.
- Compiler diagnostics may be difficult to interpret in nested macros.
- Expanded code can be harder to inspect and maintain.
