# Multidimensional Arrays in C - 2D and 3D Arrays

A multidimensional array is an array with more than one dimension, used to organize data in rows, columns, layers, or other dimensions. The most commonly used multidimensional arrays are 2D and 3D arrays.

A 2D array stores elements in rows and columns and is commonly used for matrices and tables.

A 3D array consists of multiple 2D arrays and is useful for representing layered or volumetric data.

Multidimensional arrays are stored in contiguous memory locations in row-major order in C.

```c
#include <stdio.h>

int main(void) {
    /* Declare and initialize a 2×2 integer array.
       arr[0][0] = 10, arr[0][1] = 20,
       arr[1][0] = 30, arr[1][1] = 40
    */
    int arr[2][2] = {{10, 20}, {30, 40}};

    printf("2D Array Elements:\n");
    for (int i = 0; i < 2; i++) {
        for (int j = 0; j < 2; j++) {
            printf("%d ", arr[i][j]);
        }
        printf("\n");
    }

    return 0;
}
```

**Output**

```text
2D Array Elements:
10 20
30 40
```

**Explanation**

In this example, `arr` is a 2D integer array with 2 rows and 2 columns. Nested loops access and print each element row by row.

## Syntax

The general form of declaring N-dimensional arrays is shown below.

```c
type arrName[size1][size2] /* ... */ [sizeN];
```

| Parameter | Description |
| --- | --- |
| `type` | Type of data to be stored in the array |
| `arrName` | Name assigned to the array |
| `size1`, `size2`, …, `sizeN` | Size of each dimension |

## Size of Multidimensional Arrays

The total number of elements is obtained by multiplying the sizes of all dimensions. The total memory occupied is the number of elements multiplied by the size of one element.

For `int arr[10][20]`, the total number of elements is 10 × 20 = 200.

If the size of `int` is 4 bytes, the total size is 10 × 20 × 4 = 800 bytes.

> [!NOTE]
> The size of `int` depends on the implementation.

## Types of Multidimensional Arrays

C supports arrays with multiple dimensions. 2D and 3D arrays are among the most commonly used.

## 1. 2D Arrays

A two-dimensional (2D) array stores elements in rows and columns. It can be visualized as a table where each element is identified by a row index and a column index.

If a 2D array has `m` rows and `n` columns, row indices range from 0 to `m - 1` and column indices range from 0 to `n - 1`. Both row and column indexing starts from 0 in C.

### Declaration of a 2D Array

A 2D array with `m` rows and `n` columns can be created as follows.

```c
type arr_name[m][n];
```

For example, declare a two-dimensional integer array named `arr` with 10 rows and 20 columns.

```c
int arr[10][20];
```

### Initialization of 2D Arrays

We can initialize a 2D array using a comma-separated list of values enclosed in curly braces.

```c
int arr[3][4] = {
    {0, 1, 2, 3},
    {4, 5, 6, 7},
    {8, 9, 10, 11}
};
```

Alternatively, use a flat initializer list.

```c
int arr[3][4] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11};
```

During initialization, elements are filled row by row from left to right and top to bottom. Each inner brace represents one row.

When using list initialization, the row size can be omitted. The compiler determines it from the initializer.

```c
type arr_name[][n] = { /* values */ };
```

The number of columns must still be specified.

> [!IMPORTANT]
> The number of initializer values must not exceed the total number of elements in the array. With nested braces, each row must also respect its declared length.

### Accessing Elements

An element in a two-dimensional array is accessed using row and column indices inside array subscript operators.

```c
arr_name[i][j]
```

### 2D Array Traversal

Traversal of a 2D array means accessing every element one by one. Nested loops traverse rows in the outer loop and columns in the inner loop.

```c
for (int i = 0; i < row; i++) {
    for (int j = 0; j < col; j++) {
        arr[i][j];
    }
}
```

The following example demonstrates row-by-row traversal.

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

**Output**

```text
arr[0][0]: 0    arr[0][1]: 1
arr[1][0]: 2    arr[1][1]: 3
arr[2][0]: 4    arr[2][1]: 5
```

### Storage of 2D Arrays in Memory

A 2D array is stored in contiguous memory locations. Since computer memory is linear, the array is stored in linear form.

- **Row-major order** stores all elements of one row first, then the next row. C uses this order.
- **Column-major order** stores all elements of one column first, then the next column.

An element's address can be calculated from the base address and its indices, allowing efficient random access.

### Passing 2D Arrays to Functions

A function parameter for a 2D array specifies the column count so the compiler can determine the size of each row.

```c
void printArray(int arr[][3], int rows) {
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < 3; j++) {
            printf("%d ", arr[i][j]);
        }
    }
}
```

## 2. 3D Array in C

A three-dimensional array in C is a collection of two-dimensional arrays. It can be visualized as multiple 2D arrays stacked on top of each other.

### Declaration of a 3D Array in C

We can declare a 3D array with `x` 2D arrays, each having `m` rows and `n` columns, using the following syntax.

```c
type arr_name[x][m][n];
```

For example

```c
int arr[2][2][2];
```

This creates an array containing

- 2 layers
- 2 rows in each layer
- 2 columns in each row

### Initialization of 3D Arrays in C

Initialization is similar to that of 2D arrays. As the number of dimensions increases, the number of nested braces also increases.

```c
int arr[2][3][2] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11};
```

Alternatively, use nested braces.

```c
int arr[2][3][2] = {
    {{1, 1}, {2, 3}, {4, 5}},
    {{6, 7}, {8, 9}, {10, 11}}
};
```

The same nested initialization can be written across multiple lines.

```c
int arr[2][3][2] = {
    {
        {1, 1},
        {2, 3},
        {4, 5}
    }, {
        {6, 7},
        {8, 9},
        {10, 11}
    }
};
```

It can also be initialized using a flat initializer list.

```c
int arr[2][3][2] = {
    1, 2, 3, 4, 5, 6,
    7, 8, 9, 10, 11, 12
};
```

When initializing a 3D array, the first dimension can be omitted if enough initializer information is provided.

```c
int arr[][3][2] = {
    {
        {1, 2},
        {3, 4},
        {5, 6}
    }
};
```

The sizes of the second and subsequent dimensions must be specified in these declarations.

### Accessing Elements of a 3D Array

A 3D array element is accessed using three indices.

```c
array_name[depth][row][column];
```

For example

```c
arr[1][2][0];
```

Here, 1 represents the layer or depth, 2 represents the row, and 0 represents the column.

### 3D Array Traversal

Traversing a 3D array uses three nested loops. The outer loop traverses the depth, the middle loop traverses rows, and the inner loop traverses columns.

```c
for (int d = 0; d < depth; d++) {
    for (int i = 0; i < row; i++) {
        for (int j = 0; j < col; j++) {
            arr[d][i][j];
        }
    }
}
```

The following example demonstrates traversal of a 3D array.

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

**Output**

```text
arr[0][0][0] = 1   arr[0][0][1] = 1
arr[0][1][0] = 2   arr[0][1][1] = 3
arr[0][2][0] = 4   arr[0][2][1] = 5

arr[1][0][0] = 6   arr[1][0][1] = 7
arr[1][1][0] = 8   arr[1][1][1] = 9
arr[1][2][0] = 10   arr[1][2][1] = 11
```

**Explanation**

The outer loop traverses the layers, the middle loop traverses the rows within each layer, and the inner loop accesses the columns within each row.

### Storage of 3D Arrays in Memory

A 3D array in C is also stored in contiguous memory locations in row-major order. Elements are stored by traversing the last dimension first.

Since computer memory is linear, the array is stored in linear form, layer by layer (one 2D array at a time). Within each layer, elements follow row-major order. Other languages may use column-major order.

### Passing 3D Arrays to Functions

Passing a 3D array to a function is similar to passing a 2D array, with an additional dimension. The trailing dimensions must be available to the function, and the depth can be passed separately because the outer array size is not retained in the parameter.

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

> [!CAUTION]
> Keep loop bounds within the array dimensions to avoid undefined behavior.

> [!TIP]
> Traverse the last dimension in the innermost loop to follow C's memory layout.
