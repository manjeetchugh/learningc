# Arrays in C

An array stores a fixed number of same-type elements contiguously. Indices range from 0 to `size - 1`.

## Declare and initialize

```text
2 4 8 12 16 18
```

```c
int arr[5];
```

```c
int arr[5] = {2, 4, 8, 12, 16};
```

Missing initializer elements become zero. Uninitialized automatic arrays have indeterminate elements; static-storage arrays default to zero. Excess initializers require a diagnostic.

## Access and update

```c
array_name[index];
```

```text
8 16 2
```

## Traverse

```c
array_name[index] = value;
```

## Element count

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

```text
1
```

This formula requires an array in scope. It does not work on a pointer parameter.
