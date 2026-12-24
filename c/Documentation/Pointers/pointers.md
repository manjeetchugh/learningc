# Pointers in C

A pointer is a variable that stores the memory address of another variable. Instead of holding a direct value, it holds the address where the value is stored in memory. It is the backbone of low-level memory manipulation in C.

A pointer is declared using its data type followed by an asterisk (*) and the pointer name, indicating the type of data it can store the address of.
A pointer variable stores the memory address of another variable, while the dereference operator (*) is used to access the value stored at that address.
The * symbol has two purposes in C: it is used to declare a pointer and to dereference a pointer to access the value it points to.

```c
#include <stdio.h>

int main(void)
{

    // Normal Variable
    int var = 10;

    // Pointer Variable ptr that stores address of var
    int *ptr = &var;

    // Directly accessing ptr will give us an address
    printf("%p", (void *)ptr);

    return 0;
}
```

**Output**

```text
0x7fffffffe9cc
```

This hexadecimal integer (starting with 0x) is the memory address.

The hexadecimal address shown is an example. Actual addresses vary between runs.

## Syntax

```c
data_type *pointer_name;
```

## Initialize the Pointer

A pointer is initialized by assigning it the address of a variable using the address operator (&)

Initializing a pointer ensures it points to a valid memory location before use.
You can also initialize a pointer to NULL if it doesn’t point to any variable yet: `int *ptr = NULL;`

```c
pointer_name = &variable;
```

## Dereference a Pointer

We have to first dereference the pointer to access the value present at the memory address. This is done with the help of dereferencing operator(*) (same operator used in declaration).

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

**Output**

```text
10
```

Note: %p is used to print pointer addresses, while %d is used to print int values. Using %d with a pointer results in undefined behavior.

> [!WARNING]
> Use `%p` with a pointer converted to `void *` to print an object address. Use `%d` for an `int` value.

## Size of Pointers

The size of a pointer in C depends on the implementation and system architecture.

On many 32-bit systems, object pointers occupy 4 bytes.
On many 64-bit systems, object pointers occupy 8 bytes.
Object pointers often have the same size on a given system. We can verify this using the sizeof operator.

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

**Output**

```text
8
8
```

The example shows two pointer types with the same size on a typical 64-bit system.

> [!NOTE]
> Pointer sizes depend on the implementation. Common 32-bit and 64-bit systems use 4 and 8 bytes respectively. C does not guarantee that all pointer types have the same size.

## Types of Pointers

Pointers can be described by their type or by the state of the address they hold.

### Null Pointer

A null pointer does not point to an object or function. It can be created by assigning NULL to a pointer variable.

A pointer of any data type can be initialized or assigned with NULL to indicate that it is not pointing to any object.
Checking for NULL helps prevent null pointer dereferences. A non-null pointer must still refer to a live object before it is dereferenced.

```c
#include <stdio.h>

int main(void) {
    // Null pointer
    int *ptr = NULL;
    
    return 0;
}
```

### Void Pointer

A void pointer (`void *`) is a generic pointer that can hold the address of any object type.

A void pointer must be converted to an appropriate object pointer type before dereferencing.
It is commonly used in generic functions and memory management routines where the data type is not known in advance.

```c
#include <stdio.h>

int main(void) {
    // Void pointer
    void *ptr;
    
    return 0;
}
```

### Wild Pointer

A wild pointer is an uninitialized pointer. Dereferencing it results in undefined behavior.

Dereferencing a wild pointer can cause program crashes, memory corruption, or unexpected results.
Always initialize pointers with a valid address or NULL before using them to avoid errors.

```c
#include <stdio.h>

int main(void) {

    // Wild Pointer
    int *ptr;
    
    return 0;
}
```

### Dangling Pointer

A dangling pointer is a pointer that refers to a memory location that has already been deallocated or freed. Accessing such a pointer leads to undefined behavior.

Dereferencing a dangling pointer can cause program crashes, incorrect results, or memory access errors.
Dangling pointers commonly occur when dynamically allocated memory is freed but the pointer is not updated or set to NULL.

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

**Output**

```text
Memory freed
```

## C Pointer Arithmetic

The pointer arithmetic refers to the arithmetic operations that can be performed on a pointer. It is slightly different from the ones that we generally use for mathematical calculations as only a limited set of operations can be performed on pointers. These operations include:

- Increment/Decrement
- Addition/Subtraction of Integer
- Subtracting Two Pointers of Same Type
- Comparing/Assigning Two Pointers of Same Type
- Comparing/Assigning with NULL

> [!CAUTION]
> Pointer arithmetic must stay within the same array or one past its end. A one-past pointer must not be dereferenced.

## Constant Pointers

In constant pointers, the memory address stored inside the pointer is constant and cannot be modified once it is defined. It will always point to the same memory address.

```c
#include <stdio.h>

int main(void) {
    int a = 90;
    int b = 50;

    // Creating a constant pointer
    int *const ptr = &a;
    
    // Trying to reassign it to b
    ptr = &b;

    return 0;
}
```

**Example compiler diagnostic**

```text
solution.c: In function ‘main’:
solution.c:11:9: error: assignment of read-only variable ‘ptr’
   11 |     ptr = &b;
      |         ^
```

As we try here to assign ptr a new address, the compiler throws an error because a constant pointer cannot change the memory location it was originally assigned.
A pointer to const (`const int *`) cannot be used to modify the pointed-to integer. A const pointer to const (`const int *const`) also cannot be reassigned.

## Pointer to Function

A function pointer is a pointer that stores the address of a function instead of a variable. It allows functions to be called indirectly and passed as arguments to other functions.

Function pointers enable dynamic function calls and are commonly used to implement callback functions.
They are widely used in event-driven programming, function tables, and flexible program design.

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

**Output**

```text
15
```

## Multilevel Pointers

A multilevel pointer stores the address of another pointer. The most common type is a double pointer (`**`), which points to another pointer.

Multi-level pointers can have multiple levels (such as `**`, `***`, and `****`) depending on the application.
They are commonly used for dynamic memory allocation, passing pointers to functions, and managing complex data structures.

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

**Output**

```text
var: 10
*ptr1: 10
**ptr2: 10
```

## Advantages of Pointers

Following are the major advantages of pointers in C:

- Pointers are used for dynamic memory allocation and deallocation.
- Arrays and structures can be accessed efficiently with pointers.
- Pointers are useful for accessing memory locations.
- Pointers are used to form complex data structures such as linked lists, graphs, trees, etc.

## Issues with Pointers

Pointers are vulnerable to errors and have following disadvantages:

- Memory corruption can occur if an incorrect value is provided to pointers.
- Pointers are a little bit complex to understand.
- Losing the last pointer to an allocated block can cause a memory leak.
- Uninitialized pointers might cause a segmentation fault.
