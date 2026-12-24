# C - Pointer to Pointer (Double Pointer)

A double pointer in C is a pointer that stores the address of another pointer. It is also known as a pointer to a pointer because it points to another pointer.

The first pointer stores the address of a variable, while the double pointer stores the address of that first pointer.

Double pointers are commonly used for dynamic memory allocation, passing pointers to functions, and working with multidimensional data structures.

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

**Output**

```text
var: 10
*ptr1: 10
**ptr2: 10
```

## Explanation

`ptr1` stores the address of the integer variable `var`, while `ptr2` stores the address of the pointer `ptr1`.

`**ptr2` first accesses `ptr1` and then dereferences it to retrieve the value stored in `var`.

## Size of a Double Pointer

A double pointer stores an address, and on many systems it has the same size as a single object pointer. Pointer sizes depend on the implementation.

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

**Example output**

```text
8 bytes
8 bytes
```

> [!NOTE]
> The output depends on the compiler and system architecture. C does not guarantee that every pointer type has the same size.

## Create a Dynamic 2D Array

Double pointers are useful for creating a dynamically sized collection of rows, where each row can have a different number of elements.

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

**Output**

```text
1 2 3
4 5 6
```

### Explanation

A 2D array can be visualized as rows and columns. In this example, the double pointer points to an array of row pointers, and each row is allocated separately using `malloc()`.

> [!IMPORTANT]
> Separately allocated rows need not be contiguous in memory. Free each row before freeing the array of row pointers.

## Pass an Array of Strings to a Function

An array of strings can be represented as an array of pointers. Each pointer stores the address of a string.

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

**Output**

```text
Geek
Geeks
Geekfor
```

### Explanation

The array of pointers is passed to the function as a pointer to its first element. The double pointer lets the function access each string. Here, `const` prevents modification of the string literals through these pointers.

## Applications of Double Pointers in C

- Dynamically allocate arrays of row pointers for multidimensional data.
- Represent multilevel data, such as documents containing paragraphs, sentences, and words.
- Manipulate pointers to nodes in data structures.
- Pass a pointer to a function that needs to update the caller's pointer.

## Multilevel Pointers in C

A multilevel pointer points to another pointer. C supports multiple levels of pointers, such as double and triple pointers, depending on the program's requirements.

A triple pointer (`int ***ptr`) can store the address of a double pointer, which in turn points to a single pointer.

Multilevel pointers are commonly used in complex data structures, dynamic memory allocation, and functions that need to modify multiple levels of pointers.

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

**Output**

```text
Value of num: 10
Value using single pointer: 10
Value using double pointer: 10
```

> [!CAUTION]
> Additional pointer levels can make programs harder to understand and more vulnerable to errors. Check pointer validity before dereferencing.
