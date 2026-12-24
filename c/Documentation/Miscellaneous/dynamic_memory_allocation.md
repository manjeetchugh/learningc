# Dynamic Memory Allocation in C

Dynamic memory allocation allows programs to allocate and manage memory at runtime according to their requirements. It is useful when the amount of memory needed is not known at compile time.

- Dynamically allocated storage is commonly called heap memory.
- Allocated memory can be resized using `realloc()`.
- Dynamically allocated memory should be released using `free()` when it is no longer needed.

## Dynamic Memory Allocation Functions

C provides four main functions for dynamic memory management, `malloc()`, `calloc()`, `realloc()`, and `free()`. They are declared in `<stdlib.h>`.

## malloc()

The `malloc()` function allocates a contiguous block of memory. The allocated memory is uninitialized, so its contents have indeterminate values.

**Syntax**

```c
ptr = malloc(size);
```

The size specifies the number of bytes to allocate. `malloc()` returns a pointer to the allocated memory, or `NULL` if allocation fails.

### Example

Allocate memory for five integers.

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

**Output**

```text
1 2 3 4 5
```

The call to `malloc(5 * sizeof(int))` allocates enough memory for five integers. The pointer can be used like an array, and `free(ptr)` releases the memory after use.

### Checking malloc() Failure

Memory allocation may fail when the requested storage is unavailable. Check the returned pointer against `NULL` before accessing the allocation.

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

**Output**

```text
Memory allocated successfully
```

> [!NOTE]
> In C, an explicit cast such as `(int *)malloc(...)` is unnecessary. `malloc()` returns a `void *`, which can be implicitly converted to an object pointer type.

## calloc()

The `calloc()` function allocates storage for multiple elements and initializes all allocated bytes to zero.

**Syntax**

```c
ptr = calloc(number_of_elements, size_of_each_element);
```

Unlike `malloc()`, `calloc()` accepts the number of elements and the size of each element separately. It returns a pointer to the allocated storage or `NULL` on failure.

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

**Output**

```text
0 0 0 0 0
```

The call to `calloc(5, sizeof(int))` allocates memory for five integers, initialized to zero. The pointer can access the allocated memory like an array.

## free()

The `free()` function releases dynamically allocated memory that is no longer required. Memory allocated by `malloc()`, `calloc()`, or `realloc()` should eventually be released.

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

**Output**

```text
0 0 0 0 0
```

After `free(ptr)`, the pointer no longer refers to a live allocation. Setting `ptr` to `NULL` helps prevent accidental use through that variable.

> [!CAUTION]
> Do not dereference a freed pointer or free the same allocation twice. Other pointers to the allocation also become invalid.

## realloc()

The `realloc()` function changes the size of a previously allocated block. It can increase or decrease the amount of dynamically allocated memory.

**Syntax**

```c
temp = realloc(ptr, new_size);
```

On success, `realloc()` returns a pointer to the resized block, which may have moved. For a nonzero requested size, failure returns `NULL` and leaves the original allocation intact.

### Example

Initially allocate five integers, then resize the block to hold ten.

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

**Output**

```text
1 2 3 4 5 6 7 8 9 10
```

A temporary pointer safely handles reallocation failure without losing the original memory block.

> [!IMPORTANT]
> Do not assign the result of `realloc()` directly to the only pointer holding the original allocation. If reallocation fails, that assignment can lose access to the block.

The following example updates the pointer only after successful reallocation.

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

## Practical Example

Resize an allocation from five integers to eight, then shrink it back to five. This illustrates how a dynamically growing array can manage its capacity.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(5 * sizeof *ptr);
    if (ptr == NULL) {
        printf("Memory Allocation Failed\n");
        return 1;
    }

    int *temp = realloc(ptr, 8 * sizeof *ptr);
    if (temp == NULL) {
        free(ptr);
        return 1;
    }
    ptr = temp;

    for (int i = 0; i < 5; i++) {
        ptr[i] = (i + 1) * 10;
    }

    temp = realloc(ptr, 5 * sizeof *ptr);
    if (temp == NULL) {
        free(ptr);
        return 1;
    }
    ptr = temp;

    for (int i = 0; i < 5; i++) {
        printf("%d ", ptr[i]);
    }
    free(ptr);
    return 0;
}
```

**Output**

```text
10 20 30 40 50
```

## Common Issues in Dynamic Memory Allocation

- **Memory leaks** — Losing access to allocated memory without freeing it can exhaust resources.
- **Dangling pointers** — Using a pointer after its allocation has been freed can cause undefined behavior.
- **Fragmentation** — Repeated allocations and deallocations can leave memory divided into less useful blocks.
- **Allocation failures** — Check allocation results and handle failures before accessing memory.
