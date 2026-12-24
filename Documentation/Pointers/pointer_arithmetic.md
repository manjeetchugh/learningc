# Pointer Arithmetic in C

An offset moves by elements of the pointed-to type. For an `int *`, `ptr + 1` advances by `sizeof(int)` bytes.

| Operation | Meaning |
| --- | --- |
| `ptr++`, `ptr--` | Move one element |
| `ptr + n`, `ptr - n` | Move by `n` elements |
| `end - start` | Element distance within the same array, as `ptrdiff_t` |
| `==`, `!=` | Compare pointers for equality |
| `<`, `>`, `<=`, `>=` | Order positions within an array |

> [!CAUTION]
> Stay within the array or one past its end. Never dereference the one-past pointer. Subtracting unrelated pointers is undefined.

## Traverse an array

```c
#include <stdio.h>

int main(void) {
    int arr[] = {1, 2, 3, 4, 5};
    size_t n = sizeof arr / sizeof arr[0];
    int *ptr = arr;

    for (size_t i = 0; i < n; i++) {
        printf("%d ", ptr[0]);
        ptr++;
    }

    return 0;
}
```

## Pointer difference

```c
#include <stdio.h>
#include <stddef.h>

int main(void) {
    int values[2] = {4, 6};
    int *ptr1 = &values[1];
    int *ptr2 = &values[0];

    printf("ptr1 = %p, ptr2 = %p\n", (void *)ptr1, (void *)ptr2);
    ptrdiff_t difference = ptr1 - ptr2;
    printf("Subtraction of ptr1 & ptr2 is %td\n", difference);

    return 0;
}
```

## Comparison and null pointers

```c
#include <stdio.h>

int main(void) {
    int arr[5] = {0};
    int *ptr1 = arr;
    int *ptr2 = &arr[0];

    if (ptr1 == ptr2) {
        printf("Pointer to Array Name and First Element are Equal.");
    } else {
        printf("Pointer to Array Name and First Element are not Equal.");
    }

    return 0;
}
```

```c
#include <stdio.h>

int main(void) {
    int *ptr = NULL;

    if (ptr == NULL) {
        printf("The pointer is NULL");
    } else {
        printf("The pointer is not NULL");
    }
    return 0;
}
```

Print object addresses with `%p` and a `void *` conversion. Addresses vary across runs.

<!-- nav:start -->

---

**Step 19 of 45** · ⬅️ [Pointers](pointers.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Double pointers](double_pointer.md) ➡️

<!-- nav:end -->
