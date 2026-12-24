# C Structures

A structure in C is a user-defined data type that groups related variables of different data types under a single name. It is useful for representing real-world entities and organizing related data into a single unit.

The `struct` keyword is used to define a structure, and its variables are called members. Structure members can have different valid data types, including arrays, pointers, and other structures.

Structures are widely used to represent students, employees, and products, and to build data structures such as linked lists and trees.

```c
#include <stdio.h>

// Defining a structure
struct A {
    int x;
};

int main(void) {

    // Creating a structure variable
    struct A a;

    // Initializing member
    a.x = 11;

    printf("%d", a.x);
    return 0;
}
```

**Output**

```text
11
```

**Explanation**

A structure `A` is defined to hold an integer member `x`. A variable `a` of type `struct A` is created and its member `x` is set to 11 using the dot operator. The value of `a.x` is then printed.

## Basic Operations on Structures

### 1. Access Structure Members

To access or modify members of a structure, use the dot operator (`.`) with a structure variable. When working with a pointer to a structure, use the arrow operator (`->`) to access its members.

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

**Output**

```text
Age: 20
Marks: 85.5
Age using pointer: 20
Marks using pointer: 85.5
```

**Explanation**

`s` is a structure variable, while `ptr` stores its address. The code accesses the same age and marks members through both `s` and `ptr`.

### 2. Initialize Structure Members

Structure members cannot be initialized inside the structure definition in C. They can be initialized when declaring a structure variable using initializer lists.

```c
#include <stdio.h>

// Defining a structure to represent a student
struct Student
{
    char name[50];
    int age;
    float grade;
};

int main(void)
{

    // Declaring and initializing a structure variable
    struct Student s1 = {"Rahul", 20, 18.5};

    // Designated Initializing another structure
    struct Student s2 = {.age = 18, .name = "Vikas", .grade = 22};

    // Accessing structure members
    printf("%s\t%d\t%.2f\n", s1.name, s1.age, s1.grade);
    printf("%s\t%d\t%.2f\n", s2.name, s2.age, s2.grade);

    return 0;
}
```

**Output**

```text
Rahul	20	18.50
Vikas	18	22.00
```

**Explanation**

The `Student` structure contains name, age, and grade members. `s1` uses an initializer list, while `s2` uses designated initializers to specify values for individual members.

## Types of Structure Initialization

### 1. Default Initialization

An automatic structure variable declared without an initializer has indeterminate member values. Objects with static storage duration are zero-initialized. When an initializer is provided, members not explicitly initialized are zero-initialized.

> [!NOTE]
> Arrays and strings cannot be assigned directly using the assignment operator after declaration. Copy their contents using an appropriate operation.

### 2. Initialization Using an Initializer List

```c
struct structure_name str = {value1, value2, value3};
```

Values are assigned in the order members are declared in the structure definition.

### 3. Initialization Using Designated Initializers

Designated initialization allows structure members to be initialized in any order. This feature was introduced in C99.

```c
struct structure_name str = {
    .member1 = value1,
    .member2 = value2,
    .member3 = value3
};
```

C++ also supports a more restricted form of designated initialization starting with C++20.

### 4. Copy a Structure

A structure can be copied using the assignment operator.

```c
s2 = s1;
```

This creates a shallow copy. If `s1` contains a pointer to dynamically allocated memory, the pointer value is copied to `s2`. A separate copy of the resource requires a deep copy.

```c
#include <stdio.h>
#include <stdlib.h>

struct Student {
    int id;
    char grade;
};

int main(void) {
    struct Student s1 = {1, 'A'};

    // Create a copy of student s1
    struct Student s1c = s1;

    printf("Student 1 ID: %d\n", s1c.id);
    printf("Student 1 Grade: %c", s1c.grade);
    return 0;
}
```

**Output**

```text
Student 1 ID: 1
Student 1 Grade: A
```

**Explanation**

`s1` is initialized with an ID and grade, and `s1c` is created as a copy of `s1`. The copied values are accessed through `s1c` and printed.

### 5. Passing a Structure to a Function

A structure can be passed to a function like other variables. Passing a pointer can avoid copying a large structure and allows the function to modify the original.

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

**Output**

```text
a.x: 10 	b.x: 11
```

**Explanation**

`a` is passed to `increment()` by value, while `b` is passed by pointer. The change to `a.x` affects only its copy, whereas `b->x` modifies the original structure.

### 6. typedef for Structures

The `typedef` keyword defines an alias for an existing type. For a structure, it can simplify declarations by providing a name that can be used without the `struct` keyword.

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

**Output**

```text
var1.a = 20
var2.x = 314
```

**Explanation**

`str1` and `str2` are aliases for unnamed structures, allowing the creation of structure variables `var1` and `var2` using these names.

## Size of a Structure

The size of a structure is not necessarily equal to the sum of the sizes of its members because the compiler may add padding bytes to satisfy alignment requirements.

- **Structure padding** adds bytes between or after members to align data in memory.
- **Structure packing** reduces or removes padding to minimize memory usage.
- Packing can be requested using compiler-specific features such as `#pragma pack` or `__attribute__((packed))`.

> [!CAUTION]
> Packed structures can have alignment and portability implications. Use `sizeof` to check the size on the target implementation.

## Nested Structures

A nested structure contains another structure as a member. This allows related data to be grouped within a larger structure.

A structure can be nested in two ways.

- **Embedded structure nesting** declares the inner structure within the parent definition.
- **Separate structure nesting** declares the structures separately and then uses one as a member of the other.

### Accessing Nested Members

Nested members can be accessed using the dot operator twice.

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

**Output**

```text
p.a = 25
p.b.x = 195
p.b.c = A
```

**Explanation**

The structure `parent` contains another structure `child` as a member. The parent is initialized with values for both its own member and the child structure's members.

## Structure Pointer

A pointer to a structure allows access to structure members using the arrow operator (`->`).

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

**Output**

```text
1 2
```

**Explanation**

`ptr` holds the address of the structure variable `p`. The `->` operator dereferences the pointer and accesses the members `x` and `y`.

## Self-Referential Structures

A self-referential structure contains a pointer member that points to another object of the same structure type. These structures are commonly used to implement linked lists, trees, and graphs.

```c
struct Node {
    int data;
    struct Node *next;
};
```

## Bit Fields

Bit fields specify the width of structure members in bits. When the maximum width is known, bit fields can help reduce memory usage.

```c
struct Status {
    unsigned int isReady : 1;
    unsigned int error : 1;
};
```

Here, `isReady` and `error` each have a width of one bit.

> [!NOTE]
> The allocation and layout of bit fields are implementation-dependent.

## Uses of Structures in C

- Create custom data types for students, employees, dates, and complex numbers.
- Group related data of different types into a single unit.
- Implement linked lists, trees, stacks, and graphs.
- Pass related values to functions and return multiple related values from a function.
- Model records in student management, employee management, and banking systems.
