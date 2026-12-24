# Storage Classes in C

Storage class specifiers help determine an identifier's linkage and an object's storage duration. Scope and storage duration are distinct properties.

Four commonly used storage classes are `auto`, `static`, `register`, and `extern`.

## auto

`auto` specifies automatic storage duration for a block-scope object. Ordinary local variables have automatic storage duration by default.

- **Scope** — Block
- **Initial value** — Indeterminate if no initializer is provided
- **Lifetime** — Until execution leaves the associated block

```c
#include <stdio.h>

int main(void) {
    auto int x = 10;
    printf("%d", x);
    return 0;
}
```

**Output**

```text
10
```

The `auto` keyword is optional here. It is not used to declare functions in C.

## static

A local static variable retains its value between calls and has storage duration spanning the program's execution. It is initialized once and defaults to zero if no initializer is provided.

```c
#include <stdio.h>

void counter(void) {
    static int count = 0;
    count++;
    printf("Count = %d\n", count);
}

int main(void) {
    counter();
    counter();
    return 0;
}
```

**Output**

```text
Count = 1
Count = 2
```

The local `count` has block scope and no linkage. At file scope, `static` gives an object or function internal linkage.

## register

`register` declares an automatic block-scope object and suggests fast access. The compiler may ignore the suggestion.

- **Scope** — Block
- **Initial value** — Indeterminate if no initializer is provided
- **Lifetime** — Until execution leaves the associated block

```c
#include <stdio.h>

int main(void) {
    register int i;
    for (i = 0; i < 5; i++) {
        printf("%d ", i);
    }
    return 0;
}
```

**Output**

```text
0 1 2 3 4
```

> [!NOTE]
> In C, the address-of operator cannot be applied to an object declared `register`. Modern compilers generally make register allocation decisions automatically.

## extern

`extern` can declare an object defined elsewhere. A declaration without an initializer generally refers to an existing definition. A file-scope definition has static storage duration and is zero-initialized if no initializer is given.

For example, define the global variable in `main.c` and access it in `printVar.c`.

### main.c

```c
int globalVar = 100;

void printGlobalVar(void);

int main(void) {
    printGlobalVar();
    return 0;
}
```

### printVar.c

```c
#include <stdio.h>

extern int globalVar;

void printGlobalVar(void) {
    printf("Global variable is: %d\n", globalVar);
}
```

Compile both files together with GCC.

```sh
gcc main.c printVar.c -o main
```

**Output**

```text
Global variable is: 100
```

> [!IMPORTANT]
> `extern` does not always mean the object is defined in another file. A visible prior declaration can be in the same translation unit, and an `extern` declaration with an initializer is a definition.
