# Pointers in C

A pointer stores an address. Use `&` to obtain an object's address and `*` to access the pointed-to value.

```c
data_type *pointer_name;
```

```c
pointer_name = &variable;
```

```c
#include <stdio.h>

int main(void) {
    int var = 10;
    
    // Store address of var variable
    int *ptr = &var;
    
    // Dereferencing ptr to access the value
    printf("%d", *ptr);
    
    return 0;
}
```

## Pointer types and states

| Form | Meaning |
| --- | --- |
| `int *p` | Pointer to an integer |
| `void *p` | Generic object pointer; convert to the appropriate type before dereferencing |
| `int *p = NULL` | Null pointer |
| `const int *p` | Cannot modify the integer through `p` |
| `int *const p` | Cannot reassign `p` |

```c
#include <stdio.h>

int main(void) {
    // Null pointer
    int *ptr = NULL;
    
    return 0;
}
```

```c
#include <stdio.h>

int main(void) {
    // Void pointer
    void *ptr;
    
    return 0;
}
```

> [!CAUTION]
> Never dereference an uninitialized, null or dangling pointer. A non-null pointer must still refer to a live object.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(sizeof *ptr);
    if (ptr == NULL) {
        return 1;
    }

    // After below free call, ptr becomes a dangling pointer
    free(ptr);
    printf("Memory freed\n");

    // removing Dangling Pointer
    ptr = NULL;

    return 0;
}
```

## Size and formatting

```c
#include <stdio.h>

int main(void) {
    int *ptr1;
    char *ptr2;
    
    // Finding size using sizeof()
    printf("%zu\n", sizeof(ptr1));
    printf("%zu", sizeof(ptr2));
    
    return 0;
}
```

Sizes vary by implementation. Print object pointers with `%p` and a `void *` conversion.

## Arithmetic and function pointers

Stay within the same array or one past its end. Function pointers use a compatible function signature.

```c
#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int main(void) {
  
    // Declare a function pointer that matches
    // the signature of add() function
    int (*fptr)(int, int);

    // Assign address of add()
    fptr = &add;

    // Call the function via ptr
    printf("%d", fptr(10, 5));

    return 0;
}
```

## Double pointers

```c
#include <stdio.h>

int main(void) {
    int var = 10;
  
    // Pointer to int
    int *ptr1 = &var;
  
    // Pointer to pointer (double pointer)
    int **ptr2 = &ptr1;  

    // Accessing values using all three
    printf("var: %d\n", var);          
    printf("*ptr1: %d\n", *ptr1);
    printf("**ptr2: %d", **ptr2);

    return 0;
}
```

<!-- nav:start -->

---

**Step 18 of 45** · ⬅️ [String functions](../Arrays%20and%20Strings/string_functions.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Pointer arithmetic](pointer_arithmetic.md) ➡️

<!-- nav:end -->
