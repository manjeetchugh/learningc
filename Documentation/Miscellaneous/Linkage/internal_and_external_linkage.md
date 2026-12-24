# Internal and External Linkage in C

Linkage connects declarations of the same entity. Scope controls name visibility. A translation unit is a source file after preprocessing.

| Linkage | Scope of connection | Common form |
| --- | --- | --- |
| Internal | Same translation unit | File-scope `static` |
| External | Across translation units | `extern` declaration |
| None | No connection to other declarations | Local variables and parameters |

## Internal linkage

```c
static data_type identifier;
```

```c
#include <stdio.h>

static int count = 10;

int main(void) {
    printf("%d", count);
    return 0;
}
```

## External linkage

```c
extern data_type identifier;
```

```c
/* count.c */
int count = 10;
```

```c
/* main.c */
#include <stdio.h>

extern int count;

int main(void) {
    printf("%d\n", count);
    return 0;
}
```

> [!NOTE]
> An `extern` declaration can inherit internal linkage from a visible declaration. An initializer makes it a definition.

## No linkage

A block-scope `static` variable has no linkage despite its static storage duration.

```c
#include <stdio.h>

int main(void) {
    int count = 10;
    printf("%d", count);
    return 0;
}
```

<!-- nav:start -->

---

**Step 36 of 45** · ⬅️ [Storage classes](../Storage%20Classes/storage_classes.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Error handling](../Error%20Handling/error_handling.md) ➡️

<!-- nav:end -->
