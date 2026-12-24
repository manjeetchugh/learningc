# Function Pointers in C

A function pointer stores a function's address. Use it for callbacks or runtime selection.

## Declare and call

```c
return_type (*pointer_name)(parameter_types);
```

```c
int (*fptr)(int, int);
```

```c
pointer_name = &function_name;
```

```c
pointer_name = function_name;
```

The parentheses distinguish a pointer to a function from a function returning a pointer. Use a compatible signature. Standard C does not allow function-pointer arithmetic.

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

## Callback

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

## Function pointers in a structure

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

## Function table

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

Arrays of function pointers support indexed selection. Check division by zero; use a distinct error channel if every numeric result is valid.

<!-- nav:start -->

---

**Step 21 of 45** · ⬅️ [Double pointers](double_pointer.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Structures](../Structures/structures.md) ➡️

<!-- nav:end -->
