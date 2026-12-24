# Memory Layout of C Programs

Typical regions are implementation-dependent.

| Region | Typical contents |
| --- | --- |
| Text | Executable instructions |
| Data | Initialized static-storage objects |
| BSS | Zero-initialized static-storage objects |
| Heap | Dynamically allocated storage |
| Stack | Automatic locals and call state |

C does not require this layout. Optimizations may eliminate variables or keep them in registers.

## Inspect a binary

```sh
gcc memory-layout.c -o memory-layout
size memory-layout
```

Section sizes vary by compiler, platform and optimization. Compare builds with identical settings.

```c
int global = 10;

int main(void) {
    static int i = 100;
    return 0;
}
```

## Object addresses

```c
#include <stdio.h>
#include <stdlib.h>

int gvar = 66;
const int cgvar = 1010;
int ugvar;

void foo(void) {
    int lvar = 1;
    printf("Address of lvar:\t%p\n", (void *)&lvar);
}

int main(void) {
    int *hvar = malloc(sizeof *hvar);
    if (hvar == NULL) {
        return 1;
    }

    printf("Address of cgvar:\t%p\n", (void *)&cgvar);
    printf("Address of gvar:\t%p\n", (void *)&gvar);
    printf("Address of ugvar:\t%p\n", (void *)&ugvar);
    printf("Address of hvar:\t%p\n", (void *)hvar);
    foo();
    free(hvar);
    return 0;
}
```

Convert object pointers to `void *` for `%p`. Function pointers need not convert portably to `void *`. Addresses vary across runs.

## Memory leaks

A leak leaves an allocation unreleased after it is no longer needed. Repeated leaks can exhaust memory.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(5 * sizeof *ptr);
    if (ptr == NULL) {
        printf("Memory allocation failed.\n");
        return 1;
    }

    ptr[0] = 10;
    ptr[1] = 20;
    printf("Values: %d %d\n", ptr[0], ptr[1]);

    // free(ptr);  // Omitted to demonstrate a memory leak
    return 0;
}
```

Release `malloc()` and `calloc()` allocations with `free()`. Avoid overwriting the last pointer to a live allocation.

<!-- nav:start -->

---

**Step 25 of 45** · ⬅️ [Enums](../../Structures/enums.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Dynamic allocation](dynamic_memory_allocation.md) ➡️

<!-- nav:end -->
