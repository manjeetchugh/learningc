# Unions in C

A union is a user-defined data type that allows storing different data types in the same memory location. Its members share storage, so typically only the most recently written member is used at a time.

Updating one member can overwrite the stored representation of another. Unions are useful for saving memory when only one of several data members is needed at a time.

```c
#include <stdio.h>

union Student {
    int rollNo;
    float height;
    char firstLetter;
};

int main(void) {
    // Declare a union variable
    union Student data;

    // Assign and print each member before writing the next
    data.rollNo = 21;
    printf("%d\n", data.rollNo);
    data.height = 5.2f;
    printf("%.2f\n", data.height);
    data.firstLetter = 'N';
    printf("%c", data.firstLetter);

    return 0;
}
```

**Output**

```text
21
5.20
N
```

## Union Declaration

A union is declared similarly to a structure. Provide the name of the union and define its member variables.

```c
union UnionName {
    data_type member1;
    data_type member2;
    /* Additional members */
};
```

## Size of a Union

A union must be large enough to hold its largest member. Its size may include padding to satisfy alignment requirements.

```c
#include <stdio.h>

union A {
    int x;
    char y;
};

union B {
    int arr[10];
    char y;
};

int main(void) {
    // Find sizes using the sizeof operator
    printf("Sizeof A: %zu\n", sizeof(union A));
    printf("Sizeof B: %zu\n", sizeof(union B));
    return 0;
}
```

**Example output**

```text
Sizeof A: 4
Sizeof B: 40
```

> [!NOTE]
> These sizes are illustrative. The actual sizes depend on the implementation and alignment requirements.

The members of each union share storage beginning at the same address. In `union A`, the integer and character share that storage. In `union B`, the array and character share it.

## Nested Union

In C, a union can contain another union. Nested unions help organize related data while sharing memory among members.

```c
#include <stdio.h>

// Define a union with different data types
union Student {
    int rollNo;
    union Academic {
        int marks;
    } performance;
};

int main(void) {
    union Student abc;

    // Assign and print the roll number
    abc.rollNo = 21;
    printf("%d\n", abc.rollNo);

    // Assign and print the inner union member
    abc.performance.marks = 91;
    printf("%d", abc.performance.marks);
    return 0;
}
```

**Output**

```text
21
91
```

## Anonymous Union

An anonymous union is declared without a name or a member declarator inside a structure or union. Its members can be accessed directly through the containing object. This feature is supported in C11 and later.

```c
#include <stdio.h>

struct Student {
    int rollNo;
    union {
        int marks;
        float score;
    };
};

int main(void) {
    struct Student abc;
    abc.rollNo = 21;
    printf("%d\n", abc.rollNo);

    // Access the anonymous union member directly
    abc.marks = 91;
    printf("%d", abc.marks);
    return 0;
}
```

**Output**

```text
21
91
```

> [!IMPORTANT]
> A union declared without a tag but with a member name, such as `performance` in the previous example, still requires that member name for access.

## Applications of Unions in C

Unions can reduce memory usage by allowing multiple data types to share the same storage.

- They can represent hardware register layouts in implementation-specific code.
- They are useful when only one of several data types is needed at a time, such as an ID or a string.
- A separate tag, often an enum, can record which member currently holds the intended value.

> [!CAUTION]
> Reading a different member from the one most recently written can yield implementation-dependent results or invalid representations. Track the active member when using unions to represent alternative values.
