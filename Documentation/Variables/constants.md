# Constants in C

| Form | Meaning |
| --- | --- |
| `const int max = 100;` | Typed, read-only object |
| `#define MAX 100` | Preprocessor substitution |

## const

```c
const data_type name = value;
```

```c
#include <stdio.h>

int main() {
    const int a = 10;

    printf("%d", a);
    return 0;
}
```

## define

```c
#define CONSTANT_NAME value
```

```c
#include <stdio.h>
#define PI 3.14

int main() {
    printf("%.2f", PI);
    return 0;
}
```

A `const` object follows scope rules. A macro remains defined until `#undef` or the end of the preprocessing unit. A C `const` object is not generally an integer constant expression.

<!-- nav:start -->

---

**Step 5 of 45** · ⬅️ [Variables](variables.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Operators](../Basics/operators.md) ➡️

<!-- nav:end -->
