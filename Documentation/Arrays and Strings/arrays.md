# Arrays in C

An array stores a fixed number of same-type elements contiguously. Indices range from 0 to `size - 1`.

## Declare and initialize

```c
data_type array_name[size];
```

```c
int arr[5] = {2, 4, 8, 12, 16};
```

```c
int arr[5] = {1, 2, 3};
```

Missing initializer elements become zero. Uninitialized automatic arrays have indeterminate elements; static-storage arrays default to zero. Excess initializers require a diagnostic.

## Access and update

```c
#include <stdio.h>

int main(void) {
    int arr[5] = {2, 4, 8, 12, 16};

    printf("%d ", arr[2]); // Third element
    printf("%d ", arr[4]); // Last element
    printf("%d ", arr[0]); // First element

    return 0;
}
```

```c
#include <stdio.h>

int main(void) {
    int arr[5] = {2, 4, 8, 12, 16};

    // Update the first value of the array
    arr[0] = 1;
    printf("%d", arr[0]);

    return 0;
}
```

## Traverse

```c
#include <stdio.h>

int main(void) {
    int arr[5] = {2, 4, 8, 12, 16};

    // Print each element using a loop
    printf("Printing Array Elements\n");
    for (int i = 0; i < 5; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");

    // Print array elements in reverse
    printf("Printing Array Elements in Reverse\n");
    for (int i = 4; i >= 0; i--) {
        printf("%d ", arr[i]);
    }

    return 0;
}
```

## Element count

```c
sizeof(array) / sizeof(array[0])
```

```c
#include <stdio.h>

int main(void) {
    int arr[5] = {2, 4, 8, 12, 16};

    size_t size = sizeof(arr) / sizeof(arr[0]);
    printf("%zu", size);

    return 0;
}
```

This formula requires an array in scope. It does not work on a pointer parameter.

<!-- nav:start -->

---

**Step 14 of 45** · ⬅️ [Nested functions (GCC)](../Functions/nested_functions.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Multidimensional arrays](multidimensional_arrays.md) ➡️

<!-- nav:end -->
