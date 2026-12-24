# Unions in C

Union members share storage. Track the intended active member with a separate tag when storing alternatives.

## Declaration

```c
union UnionName {
    data_type member1;
    data_type member2;
    /* Additional members */
};
```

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

## Size

Size accommodates the largest member plus any alignment padding.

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

## Nested and anonymous unions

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

C11 anonymous union members are accessible through the containing object. A named union member still requires its name.

> [!CAUTION]
> Reading a different member can produce implementation-dependent results or invalid representations.

<!-- nav:start -->

---

**Step 23 of 45** · ⬅️ [Structures](structures.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Enums](enums.md) ➡️

<!-- nav:end -->
