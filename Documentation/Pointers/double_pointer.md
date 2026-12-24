# Double Pointers in C

A double pointer stores the address of another pointer. Dereference twice to access the original object.

```c
#include <stdio.h>

int main(void) {
    // A variable
    int var = 10;

    // Pointer to int
    int *ptr1 = &var;

    // Pointer to pointer (double pointer)
    int **ptr2 = &ptr1;

    printf("var: %d\n", var);
    printf("*ptr1: %d\n", *ptr1);
    printf("**ptr2: %d", **ptr2);
    return 0;
}
```

## Pointer size

```c
#include <stdio.h>

int main(void) {
    // Define single and double pointers
    int a = 5;
    int *ptr = &a;
    int **d_ptr = &ptr;

    // Size of double pointer
    printf("%zu bytes\n", sizeof(d_ptr));

    // Size of single pointer
    printf("%zu bytes", sizeof(ptr));
    return 0;
}
```

Pointer sizes are implementation-dependent.

## Dynamic rows

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int m = 2, n = 3;

    // Allocate memory for row pointers
    int **arr = malloc(m * sizeof *arr);
    if (arr == NULL) {
        return 1;
    }

    // Allocate memory for each row
    for (int i = 0; i < m; i++) {
        arr[i] = malloc(n * sizeof *arr[i]);
        if (arr[i] == NULL) {
            for (int j = 0; j < i; j++) {
                free(arr[j]);
            }
            free(arr);
            return 1;
        }
    }

    // Initialize with some values
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            arr[i][j] = i * n + j + 1;
        }
    }

    // Print the array
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            printf("%d ", arr[i][j]);
        }
        printf("\n");
    }

    // Free allocated memory
    for (int i = 0; i < m; i++) {
        free(arr[i]);
    }
    free(arr);
    return 0;
}
```

Separately allocated rows need not be contiguous. Free each row before the row-pointer array.

## Array of strings

```c
#include <stdio.h>

// Function that takes an array of string pointers
void print(const char **arr, int n) {
    for (int i = 0; i < n; i++) {
        printf("%s\n", *(arr + i));
    }
}

int main(void) {
    const char *arr[] = {"Geek", "Geeks", "Geekfor"};
    print(arr, 3);
    return 0;
}
```

Use `const` to prevent modification of string literals through these pointers.

## Multiple levels

```c
#include <stdio.h>

int main(void) {
    int num = 10;
    int *ptr = &num;
    int **ptr2 = &ptr;

    // Access values
    printf("Value of num: %d\n", num);
    printf("Value using single pointer: %d\n", *ptr);
    printf("Value using double pointer: %d\n", **ptr2);
    return 0;
}
```

A pointer to a pointer lets a function update the caller's pointer. Check validity at each level before dereferencing.

<!-- nav:start -->

---

**Step 20 of 45** · ⬅️ [Pointer arithmetic](pointer_arithmetic.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Function pointers](function_pointer.md) ➡️

<!-- nav:end -->
