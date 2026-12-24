# Pointer Arithmetic in C with Examples

Pointer arithmetic refers to the valid arithmetic operations that can be performed on pointers in C. Since pointers store memory addresses, only a limited set of arithmetic operations is allowed.

Pointer arithmetic includes incrementing and decrementing, adding or subtracting an integer, subtracting two pointers, and comparing pointers. Adding or subtracting an integer moves a pointer by that number of elements.

Memory addresses may change on each program execution due to ASLR (Address Space Layout Randomization) used by modern operating systems.

## How Pointer Arithmetic Works

Pointer arithmetic advances in units of the pointed-to type. The corresponding byte displacement is the integer offset multiplied by the size of the type.

For illustration, the byte address can be described as follows.

```text
New address = Current address ± (Number × Size of data type)
```

Suppose an integer pointer has an illustrative address of 1000 and `sizeof(int)` is 4.

| Expression | Illustrative address |
| --- | --- |
| `ptr + 1` | 1004 |
| `ptr + 2` | 1008 |
| `ptr - 1` | 996 |
| `ptr - 2` | 992 |

> [!CAUTION]
> These addresses illustrate scaling only. Pointer arithmetic must remain within the same array or one past its end. A one-past pointer must not be dereferenced.

## Types of Pointer Arithmetic

### Increment and Decrement of a Pointer

Incrementing a pointer advances it by one element. Decrementing it moves it back by one element.

For an integer pointer at illustrative address 1000, with `sizeof(int) = 4`, incrementing gives 1004 and decrementing gives 996, provided the resulting pointer stays within the permitted array bounds.

The following example uses arrays to demonstrate movement for `int`, `float`, and `char`. An increment advances by `sizeof(int)`, `sizeof(float)`, or `sizeof(char)` bytes respectively.

```c
#include <stdio.h>

int main(void) {
    int a[2] = {22, 23};
    int *p = a;
    printf("p = %p\n", (void *)p);
    p++;
    printf("p++ = %p\n", (void *)p);
    p--;
    printf("p-- = %p\n", (void *)p);

    float b[2] = {22.22f, 23.0f};
    float *q = b;
    printf("q = %p\n", (void *)q);
    q++;
    printf("q++ = %p\n", (void *)q);
    q--;
    printf("q-- = %p\n", (void *)q);

    char c[2] = {'a', 'b'};
    char *r = c;
    printf("r = %p\n", (void *)r);
    r++;
    printf("r++ = %p\n", (void *)r);
    r--;
    printf("r-- = %p\n", (void *)r);

    return 0;
}
```

> [!NOTE]
> Use `%p` with a `void *` conversion to print an object pointer. The representation is implementation-defined and addresses vary between runs. `%u` is unsuitable for printing pointers.

### Addition of an Integer to a Pointer

When an integer is added to a pointer, the pointer advances by that many elements. For example, adding 5 to an integer pointer with illustrative address 1000 gives 1020 if `sizeof(int)` is 4 and the result is within the permitted bounds.

```c
#include <stdio.h>

int main(void) {
    int values[4] = {4, 5, 6, 7};
    int *ptr2 = values;

    printf("Pointer ptr2 before Addition: %p\n", (void *)ptr2);
    ptr2 = ptr2 + 3;
    printf("Pointer ptr2 after Addition: %p\n", (void *)ptr2);

    return 0;
}
```

**Example output**

```text
Pointer ptr2 before Addition: 0x7ffca373da9c
Pointer ptr2 after Addition: 0x7ffca373daa8
```

### Subtraction of an Integer from a Pointer

Subtracting an integer moves a pointer backward by that number of elements. If an integer pointer has illustrative address 1000, subtracting 5 gives 980 when `sizeof(int)` is 4, provided the result remains within the permitted bounds.

```c
#include <stdio.h>

int main(void) {
    int values[4] = {4, 5, 6, 7};
    int *ptr2 = values + 3;

    printf("Pointer ptr2 before Subtraction: %p\n", (void *)ptr2);
    ptr2 = ptr2 - 3;
    printf("Pointer ptr2 after Subtraction: %p\n", (void *)ptr2);

    return 0;
}
```

**Example output**

```text
Pointer ptr2 before Subtraction: 0x7ffd718ffebc
Pointer ptr2 after Subtraction: 0x7ffd718ffeb0
```

### Subtraction of Two Pointers

Two pointers into the same array, including its one-past position, can be subtracted if the result is representable as `ptrdiff_t`. The result is the number of elements between them.

For example, two integer elements at illustrative addresses 1000 and 1004 are one element apart if `sizeof(int)` is 4.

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

**Output**

```text
Subtraction of ptr1 & ptr2 is 1
```

The address line varies between runs.

> [!IMPORTANT]
> Subtracting pointers to unrelated objects has undefined behavior, even when their types match. Adding two pointers is not allowed.

### Comparison of Pointers

C provides the operators `>`, `>=`, `<`, `<=`, `==`, and `!=` for pointer comparisons under the applicable type and ordering rules. For array traversal, relational comparisons can be used between pointers into the same array and its one-past position.

1. Initialize an array and point the pointers at its elements.
2. Check the condition using a comparison operator.
3. Display the result.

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

**Output**

```text
Pointer to Array Name and First Element are Equal.
```

### Comparison to NULL

A pointer can be compared with `NULL` or assigned `NULL` to indicate that it points to no object or function. Null pointers are commonly used in error handling.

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

**Output**

```text
The pointer is NULL
```

### Comparison Operators on Pointers Using an Array

The following approach counts odd and even numbers in an array using a pointer.

1. Declare the array and determine its length.
2. Set the pointer to the first element.
3. Initialize the even and odd counts to zero.
4. Check each element and increment the pointer to move to the next one.
5. Print the result.

```c
#include <stdio.h>

int main(void) {
    int arr[] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
    size_t n = sizeof arr / sizeof arr[0];
    int *ptr = arr;
    int count_even = 0;
    int count_odd = 0;

    for (size_t i = 0; i < n; i++) {
        if (*ptr % 2 == 0) {
            count_even++;
        }
        if (*ptr % 2 != 0) {
            count_odd++;
        }
        ptr++;
    }

    printf("No of even elements in an array is : %d\n", count_even);
    printf("No of odd elements in an array is : %d\n", count_odd);
    return 0;
}
```

**Output**

```text
No of even elements in an array is : 5
No of odd elements in an array is : 5
```

## Pointer Arithmetic on Arrays

Pointers store memory addresses, so arithmetic on pointers follows specific rules. Subtracting two pointers into the same array returns the number of elements between them.

In most expressions, an array name is converted to a pointer to its first element. Thus `arr` and `&arr[0]` can both be used to reference the first element. The array itself is not a pointer variable.

### Program 1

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

**Output**

```text
1 2 3 4 5
```
