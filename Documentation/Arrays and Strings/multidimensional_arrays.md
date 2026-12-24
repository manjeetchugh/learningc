# Multidimensional Arrays in C

Elements are contiguous in row-major order. Total storage is the product of dimensions times `sizeof(element)`.

## 2D arrays

```c
type arr_name[m][n];
```

```c
int arr[3][4] = {
    {0, 1, 2, 3},
    {4, 5, 6, 7},
    {8, 9, 10, 11}
};
```

```c
arr_name[i][j]
```

```c
#include <stdio.h>

int main(void) {
    // Create and initialize an array with 3 rows and 2 columns
    int arr[3][2] = {{0, 1}, {2, 3}, {4, 5}};

    // Print each array element's value
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 2; j++) {
            printf("arr[%d][%d]: %d    ", i, j, arr[i][j]);
        }
        printf("\n");
    }
    return 0;
}
```

Indices start at zero. The first dimension may be omitted in an initializer; later dimensions must be known.

## Pass to a function

```c
void printArray(int arr[][3], int rows) {
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < 3; j++) {
            printf("%d ", arr[i][j]);
        }
    }
}
```

The column count determines the row stride.

## 3D arrays

```c
type arr_name[x][m][n];
```

```c
int arr[2][3][2] = {
    {{1, 1}, {2, 3}, {4, 5}},
    {{6, 7}, {8, 9}, {10, 11}}
};
```

```c
arr[1][2][0];
```

```c
#include <stdio.h>

int main(void) {
    // Create and initialize the 3-dimensional array
    int arr[2][3][2] = {
        {{1, 1}, {2, 3}, {4, 5}},
        {{6, 7}, {8, 9}, {10, 11}}
    };

    // Loop through the depth
    for (int i = 0; i < 2; ++i) {
        // Loop through the rows of each depth
        for (int j = 0; j < 3; ++j) {
            // Loop through the columns of each row
            for (int k = 0; k < 2; ++k) {
                printf("arr[%i][%i][%i] = %d   ", i, j, k, arr[i][j][k]);
            }
            printf("\n");
        }
        printf("\n\n");
    }
    return 0;
}
```

```c
void printArray(int arr[][3][2], int depth) {
    for (int d = 0; d < depth; d++) {
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 2; j++) {
                printf("%d ", arr[d][i][j]);
            }
        }
    }
}
```

Each index selects a layer, row or column respectively.

<!-- nav:start -->

---

**Step 15 of 45** · ⬅️ [Arrays](arrays.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Strings](strings.md) ➡️

<!-- nav:end -->
