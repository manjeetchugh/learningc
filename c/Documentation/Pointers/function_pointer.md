# Function Pointer in C

A function pointer is a pointer that stores the address of a function, allowing the function to be called indirectly through the pointer. It provides flexibility in invoking functions dynamically.

Function pointers are commonly used to implement callback functions, event handling, and dynamic function selection. They are also useful in function tables, menu-driven programs, and achieving polymorphic behavior in C.

```c
#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int main(void) {
    // Declare a function pointer matching the signature of add()
    int (*fptr)(int, int);

    // Assign the address of add()
    fptr = &add;

    // Call the function via the pointer
    printf("%d", fptr(10, 5));
    return 0;
}
```

**Output**

```text
15
```

### Explanation

The program defines a function `add()` and stores its address in the function pointer `fptr`. The function is then invoked through `fptr`, which calculates and prints the sum of the two integers.

## Function Pointer Declaration

Function pointers are declared according to the signature of the function they will point to.

**Syntax**

```c
return_type (*pointer_name)(parameter_types);
```

| Component | Description |
| --- | --- |
| `return_type` | The type of value the function returns |
| `parameter_types` | The types of the parameters the function takes |
| `pointer_name` | The name of the function pointer |

The parentheses around `pointer_name` are necessary. Without them, the declaration describes a function returning a pointer.

A function pointer must have a compatible return type and parameter types. Declaring the correct signature allows the function to be called safely through the pointer.

```c
int (*fptr)(int, int);
```

This matches the signature of `add()` in the example above.

## Initialization

A function pointer can be initialized by assigning the address of a function.

```c
pointer_name = &function_name;
```

The address-of operator can also be omitted because a function name in this context is converted to a pointer to the function.

```c
pointer_name = function_name;
```

Assign a function with a compatible signature. An incompatible function pointer assignment requires a compiler diagnostic.

## Properties

Function pointers refer to functions and have restrictions that differ from object pointers.

- They point to functions.
- They require compatible return and parameter types when called.
- They can point to different functions with matching signatures.
- Standard C does not support arithmetic on function pointers, including increment and decrement.
- Arrays of function pointers can be used to build function tables.

## Applications with Examples

The following programs demonstrate common applications of function pointers.

### Function Pointers as Arguments (Callbacks)

One useful application is passing functions as arguments to other functions. This allows you to specify which function to call at runtime.

```c
#include <stdio.h>

// A simple addition function
int add(int a, int b) {
    return a + b;
}

// A simple subtraction function
int subtract(int a, int b) {
    return a - b;
}

void calc(int a, int b, int (*op)(int, int)) {
    printf("%d\n", op(a, b));
}

int main(void) {
    // Passing different functions to calc
    calc(10, 5, add);
    calc(10, 5, subtract);
    return 0;
}
```

**Output**

```text
15
5
```

### Explanation

The `calc()` function accepts a function pointer as a parameter, allowing different operations to be performed on the same input values. Passing `add()` or `subtract()` to `calc()` enables dynamic execution of the required function through the pointer.

### Emulate Member Functions in a Structure

A C structure can contain data members and function pointers. These pointers can be used to call assigned functions with a pointer to the structure.

```c
#include <stdio.h>

// Rectangle structure with function pointers
typedef struct Rect {
    int w, h;
    void (*set)(struct Rect *, int, int);
    int (*area)(struct Rect *);
    void (*show)(struct Rect *);
} Rect;

int area(Rect *r) {
    return r->w * r->h;
}

void show(Rect *r) {
    printf("Rectangle's Width: %d, Height: %d\n", r->w, r->h);
}

void set(Rect *r, int w, int h) {
    r->w = w;
    r->h = h;
}

// Initialize the rectangle
void constructRect(Rect *r) {
    r->w = 0;
    r->h = 0;
    r->set = set;
    r->area = area;
    r->show = show;
}

int main(void) {
    Rect r;
    constructRect(&r);

    r.set(&r, 10, 5);
    r.show(&r);
    printf("Rectangle Area: %d", r.area(&r));
    return 0;
}
```

**Output**

```text
Rectangle's Width: 10, Height: 5
Rectangle Area: 50
```

### Explanation

The program stores function pointers (`set`, `area`, and `show`) inside the `Rect` structure, allowing it to behave like an object with member functions. After initialization with `constructRect()`, these functions are called through the structure to set the dimensions, display them, and calculate the rectangle's area.

### Array of Function Pointers

An array of function pointers can be used to select from a set of functions dynamically.

```c
#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int sub(int a, int b) {
    return a - b;
}

int mul(int a, int b) {
    return a * b;
}

int divd(int a, int b) {
    if (b != 0) {
        return a / b;
    }
    return -1;
}

int main(void) {
    int (*farr[])(int, int) = {add, sub, mul, divd};
    int x = 10, y = 5;

    // Call functions using the array
    printf("Sum: %d\n", farr[0](x, y));
    printf("Difference: %d\n", farr[1](x, y));
    printf("Product: %d\n", farr[2](x, y));
    printf("Divide: %d", farr[3](x, y));
    return 0;
}
```

**Output**

```text
Sum: 15
Difference: 5
Product: 50
Divide: 2
```

### Explanation

The program stores the addresses of `add()`, `sub()`, `mul()`, and `divd()` in an array of function pointers. Each function is called dynamically using an array index (`farr[i]`) to perform the required arithmetic operation on `x` and `y`, and the result is printed.

> [!NOTE]
> The division example returns -1 when the divisor is zero. In a larger program, use an error-reporting method that distinguishes errors from valid results.
