# Parameter Passing in C

C always passes arguments by value. Passing a pointer copies the address, allowing access to the caller's object.

## Value

```c
#include <stdio.h>

void func(int val) {
    val = 123;  // Modifies only the copy
}

int main() {
    int x = 1;
    func(x);
    printf("%d", x);  // Output: 1
    return 0;
}
```

## Pointer

```c
#include <stdio.h>

void func(int *val) {
    *val = 123;  // Modifies the original variable
}

int main() {
    int x = 1;
    func(&x);
    printf("%d", x);  // Output: 123
    return 0;
}
```

| Pass a value | Pass a pointer |
| --- | --- |
| Copies the object | Copies the address |
| Changes affect the local copy | Dereferencing can modify the original |
| Suitable for small values | Useful for larger objects or mutation |

Check pointers before dereferencing. Use `const` pointers to const data when mutation is unnecessary.

<!-- nav:start -->

---

**Step 10 of 45** · ⬅️ [Functions](functions.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Recursion](recursion.md) ➡️

<!-- nav:end -->
