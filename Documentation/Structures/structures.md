# Structures in C

A `struct` groups members of different types.

## Access and initialize

Use `.` for an object and `->` for a pointer.

```c
#include <stdio.h>

struct Student {
    int age;
    float marks;
};

int main(void) {

    struct Student s = {20, 85.5};

    // Accessing members using dot operator
    printf("Age: %d\n", s.age);
    printf("Marks: %.1f\n", s.marks);

    // Creating a pointer to the structure
    struct Student *ptr = &s;

    // Accessing members using arrow operator
    printf("Age using pointer: %d\n", ptr->age);
    printf("Marks using pointer: %.1f", ptr->marks);

    return 0;
}
```

```c
struct structure_name str = {value1, value2, value3};
```

```c
struct structure_name str = {
    .member1 = value1,
    .member2 = value2,
    .member3 = value3
};
```

Designated initializers (C99) name members. Unspecified members in an initializer are zero-initialized. Uninitialized automatic objects have indeterminate values.

## Copy and pass

```c
s2 = s1;
```

Assignment copies members, including pointer values. Copy pointed-to resources separately when needed.

```c
#include <stdio.h>

// Structure definition
struct A {
    int x;
};

// Function to increment values
void increment(struct A a, struct A *b) {
    a.x++;
    b->x++;
}

int main(void) {
    struct A a  = { 10 };
    struct A b  = { 10 };

    // Passing a by value and b by pointer
    increment(a, &b);

    printf("a.x: %d \tb.x: %d", a.x, b.x);
    return 0;
}
```

Passing by value copies the structure. Pass a pointer to modify the original.

## Type aliases and nesting

```c
#include <stdio.h>

// Defining structure
typedef struct {
    int a;
} str1;

// Another way of using typedef with structures
typedef struct {
    int x;
} str2;

int main(void) {

    // Creating structure variables using new names
    str1 var1 = { 20 };
    str2 var2 = { 314 };

    printf("var1.a = %d\n", var1.a);
    printf("var2.x = %d\n", var2.x);
    return 0;
}
```

```c
#include <stdio.h>

// Child structure declaration
struct child {
    int x;
    char c;
};

// Parent structure declaration
struct parent {
    int a;
    struct child b;
};

int main(void) {
    struct parent p = { 25, 195, 'A' };

    // Accessing and printing nested members
    printf("p.a = %d\n", p.a);
    printf("p.b.x = %d\n", p.b.x);
    printf("p.b.c = %c", p.b.c);
    return 0;
}
```

```c
#include <stdio.h>

// Structure declaration
struct Point {
    int x, y;
};

int main(void) {
    struct Point p = { 1, 2 };

    // ptr is a pointer to structure p
    struct Point *ptr = &p;

    // Accessing structure members using structure pointer
    printf("%d %d", ptr->x, ptr->y);

    return 0;
}
```

## Size and alignment

Padding can make `sizeof` exceed the sum of member sizes. Packing is compiler-specific and may affect alignment and portability.

```c
struct Node {
    int data;
    struct Node *next;
};
```

## Bit-fields

```c
struct Status {
    unsigned int isReady : 1;
    unsigned int error : 1;
};
```

<!-- nav:start -->

---

**Step 22 of 45** · ⬅️ [Function pointers](../Pointers/function_pointer.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Unions](unions.md) ➡️

<!-- nav:end -->
