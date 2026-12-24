# Multidimensional Arrays in C

Elements are contiguous in row-major order. Total storage is the product of dimensions times `sizeof(element)`.

## 2D arrays

```c
type arrName[size1][size2] /* ... */ [sizeN];
```

```c
int arr[10][20];
```

```c
type arr_name[][n] = { /* values */ };
```

```c
for (int i = 0; i < row; i++) {
    for (int j = 0; j < col; j++) {
        arr[i][j];
    }
}
```

Indices start at zero. The first dimension may be omitted in an initializer; later dimensions must be known.

## Pass to a function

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

The column count determines the row stride.

## 3D arrays

```text
arr[0][0]: 0    arr[0][1]: 1
arr[1][0]: 2    arr[1][1]: 3
arr[2][0]: 4    arr[2][1]: 5
```

```c
int arr[2][2][2];
```

```c
int arr[][3][2] = {
    {
        {1, 2},
        {3, 4},
        {5, 6}
    }
};
```

```c
arr[1][2][0];
```

```c
for (int d = 0; d < depth; d++) {
    for (int i = 0; i < row; i++) {
        for (int j = 0; j < col; j++) {
            arr[d][i][j];
        }
    }
}
```

Each index selects a layer, row or column respectively.
