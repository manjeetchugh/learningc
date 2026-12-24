# Storage Classes in C

Storage class specifiers affect storage duration and linkage. Scope is a separate property.

## auto

Default for ordinary local variables. Lifetime ends on leaving the block; an uninitialized value is indeterminate.

```c
#include <stdio.h>

int main(void) {
    auto int x = 10;
    printf("%d", x);
    return 0;
}
```

## static

A local static object persists across calls and defaults to zero. At file scope, `static` gives objects and functions internal linkage.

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

## register

Suggests fast access for an automatic local object. The compiler may ignore it. C prohibits applying `&` to a `register` object.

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

## extern

Declares an object that may be defined elsewhere. An `extern` declaration with an initializer is a definition.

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

Compile both files together.

```sh
gcc main.c printVar.c -o main
```

<!-- nav:start -->

---

**Step 35 of 45** · ⬅️ [Macros](../Preprocessor/macros.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Linkage](../Linkage/internal_and_external_linkage.md) ➡️

<!-- nav:end -->
