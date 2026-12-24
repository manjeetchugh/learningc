# Macros in C

The preprocessor expands macros before compilation. Uppercase names are conventional for object-like constants.

## Object-like macros

```c
#define MACRO_NAME value
```

```c
#include <stdio.h>

#define LIMIT 5

int main(void) {
    printf("LIMIT: %d", LIMIT);
    return 0;
}
```

## Chained macros

A replacement can contain another macro. The preprocessor rescans it.

```c
#include <stdio.h>

#define INSTAGRAM FOLLOWERS
#define FOLLOWERS 138

int main(void) {
    printf("%dK followers on Instagram", INSTAGRAM);
    return 0;
}
```

## Multi-line macros

End each continued line with a backslash.

```c
#include <stdio.h>

#define ELE 1, \
            2, \
            3

int main(void) {
    int arr[] = {ELE};
    for (int i = 0; i < 3; i++) {
        printf("%d  ", arr[i]);
    }
    return 0;
}
```

## Function-like macros

```c
#include <stdio.h>

#define min(a, b) (((a) < (b)) ? (a) : (b))

int main(void) {
    int a = 18, b = 76;
    printf("Minimum: %d", min(a, b));
    return 0;
}
```

> [!CAUTION]
> Arguments can be evaluated more than once. Avoid side effects such as `min(i++, j++)`. Use an inline function when appropriate.

<!-- nav:start -->

---

**Step 34 of 45** · ⬅️ [Preprocessor](c_preprocessors.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Storage classes](../Storage%20Classes/storage_classes.md) ➡️

<!-- nav:end -->
