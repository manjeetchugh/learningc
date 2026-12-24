# Dynamic Memory Allocation in C

Use `<stdlib.h>` when storage size is determined at runtime.

| Function | Purpose |
| --- | --- |
| `malloc(size)` | Allocate uninitialized bytes |
| `calloc(count, size)` | Allocate and zero bytes |
| `realloc(ptr, size)` | Resize an allocation |
| `free(ptr)` | Release an allocation |

## malloc

```c
ptr = malloc(size);
```

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(5 * sizeof(int));

    if (ptr == NULL) {
        printf("Memory allocation failed\n");
        return 1;
    }

    for (int i = 0; i < 5; i++) {
        ptr[i] = i + 1;
    }

    for (int i = 0; i < 5; i++) {
        printf("%d ", ptr[i]);
    }

    free(ptr);

    return 0;
}
```

Check for `NULL` before use. C does not require casting the returned `void *`.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(5 * sizeof(int));

    if (ptr == NULL) {
        printf("Memory allocation failed\n");
        return 1;
    }

    printf("Memory allocated successfully\n");

    free(ptr);

    return 0;
}
```

## calloc

```c
ptr = calloc(number_of_elements, size_of_each_element);
```

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = calloc(5, sizeof(int));

    if (ptr == NULL) {
        printf("Memory allocation failed\n");
        return 1;
    }

    for (int i = 0; i < 5; i++) {
        printf("%d ", ptr[i]);
    }

    free(ptr);

    return 0;
}
```

## free

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = calloc(5, sizeof(int));

    if (ptr == NULL) {
        printf("Memory allocation failed\n");
        return 1;
    }

    for (int i = 0; i < 5; i++) {
        printf("%d ", ptr[i]);
    }

    free(ptr);
    ptr = NULL;

    return 0;
}
```

Do not dereference or free a released allocation. Other pointers to it also become invalid.

## realloc

```c
temp = realloc(ptr, new_size);
```

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(5 * sizeof(int));

    if (ptr == NULL) {
        printf("Memory allocation failed\n");
        return 1;
    }

    for (int i = 0; i < 5; i++) {
        ptr[i] = i + 1;
    }

    int *temp = realloc(ptr, 10 * sizeof(int));

    if (temp == NULL) {
        printf("Memory reallocation failed\n");
        free(ptr);
        return 1;
    }

    ptr = temp;

    for (int i = 5; i < 10; i++) {
        ptr[i] = i + 1;
    }

    for (int i = 0; i < 10; i++) {
        printf("%d ", ptr[i]);
    }

    free(ptr);

    return 0;
}
```

For nonzero sizes, failure leaves the original allocation intact. Assign to a temporary pointer first; success may move the block.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(5 * sizeof *ptr);
    if (ptr == NULL) {
        return 1;
    }

    int *temp = realloc(ptr, 10 * sizeof *ptr);
    if (temp == NULL) {
        printf("Memory Reallocation Failed\n");
        free(ptr);
        return 1;
    }
    ptr = temp;

    free(ptr);
    return 0;
}
```

## Common problems

- **Leak:** allocated memory is never released.
- **Dangling pointer:** a pointer refers to freed storage.
- **Fragmentation:** free space becomes divided into less useful blocks.
- **Allocation failure:** check the returned pointer.

<!-- nav:start -->

---

**Step 26 of 45** · ⬅️ [Memory layout](memory_layout.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: File handling](../File%20Handling/file_handling.md) ➡️

<!-- nav:end -->
