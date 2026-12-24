# Arrays in C

*Last updated 7 Oct 2026*

An array is a fixed-size collection of elements of the same data type stored in contiguous memory locations. Each element is accessed using an index, allowing efficient direct access.

Array indexing starts from 0, so the first element is stored at index 0. Arrays can store multiple values of the same data type under a single variable name. C supports one-dimensional arrays as well as multidimensional arrays such as 2D and 3D arrays.

```c
#include <stdio.h>

int main(void) {
    int arr[] = {2, 4, 8, 12, 16, 18};
    size_t n = sizeof(arr) / sizeof(arr[0]);

    // Printing array elements
    for (size_t i = 0; i < n; i++) {
        printf("%d ", arr[i]);
    }

    return 0;
}
```

**Output**

```text
2 4 8 12 16 18
```

## Declaration of an Array

We can declare an array by specifying the data type, array name, and number of elements inside square brackets `[]`.

**Syntax**

```c
data_type array_name[size];
```

This statement declares an array named `array_name` that can store `size` elements of the specified data type.

**Example**

```c
int arr[5];
```

This declares an array named `arr` that can store 5 integer values.

### Uninitialized Array

When a local array with automatic storage duration is declared without an initializer, its elements have indeterminate values.

```c
int arr[5];
```

Here, storage is reserved for 5 integers, but the elements have not been initialized.

> [!WARNING]
> Do not read uninitialized elements. Reading an indeterminate value can result in undefined behavior.

> [!NOTE]
> Arrays with static storage duration, such as a static array or a file-scope array, are initialized to zero if no explicit initializer is provided.

### Initialize an Array

Array initialization provides initial values to the elements of an array using curly braces.

```c
int arr[5] = {2, 4, 8, 12, 16};
```

The values are assigned sequentially, starting from index 0.

| Element | Value |
| --- | --- |
| `arr[0]` | 2 |
| `arr[1]` | 4 |
| `arr[2]` | 8 |
| `arr[3]` | 12 |
| `arr[4]` | 16 |

The number of initializer values should not exceed the declared size of the array. If fewer values are provided, the remaining elements are initialized to zero.

```c
int arr[5] = {1, 2, 3};
```

Here, only three values are provided, so the remaining two elements are initialized to 0.

| Element | Value |
| --- | --- |
| `arr[0]` | 1 |
| `arr[1]` | 2 |
| `arr[2]` | 3 |
| `arr[3]` | 0 |
| `arr[4]` | 0 |

> [!IMPORTANT]
> Providing more values than the declared array size violates a C constraint. A conforming compiler must issue a diagnostic.

```c
// Invalid: six values for five elements
int arr[5] = {1, 2, 3, 4, 5, 6};
```

## Operations on Array Elements

Arrays support common operations for storing, accessing, modifying, and processing elements.

### 1. Accessing Array Elements

An array provides direct access to its elements using their position, called the index.

**Syntax**

```c
array_name[index];
```

Array indexing starts from 0, so for an array of `n` elements, valid indices range from 0 to `n - 1`.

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

**Output**

```text
8 16 2
```

> [!CAUTION]
> Accessing an array outside its valid index range results in undefined behavior in C.

### 2. Update an Array Element

We can update an element at a given index using square brackets and the assignment operator.

**Syntax**

```c
array_name[index] = value;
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

**Output**

```text
1
```

### 3. Traverse an Array

Array traversal is the process of visiting every element of the array in a specific order. We can use loops to iterate through each element.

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

**Output**

```text
Printing Array Elements
2 4 8 12 16
Printing Array Elements in Reverse
16 12 8 4 2
```

### 4. Size of an Array

The size of an array in elements is the number of elements it can hold. For an actual array, the number of elements can be calculated using `sizeof`.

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

**Output**

```text
5
```

The `sizeof` operator returns a size in bytes. `sizeof(arr)` gives the total number of bytes in the array, and `sizeof(arr[0])` gives the size of one element. The size of `int` is implementation-dependent and is commonly 4 bytes.

> [!TIP]
> Divide the total array size by the size of one element to obtain the element count.

<!-- nav:start -->

---

**Step 13 of 14** · ⬅️ [Nested Functions (GCC)](../Functions/nested_functions.md) · 🏠 [All topics](../../README.md) · Next: [Cheatsheet](../cheatsheet.md) ➡️

<!-- nav:end -->
