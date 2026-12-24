# Inline Functions in C

`inline` permits an inline definition. The compiler decides whether to replace a call with the function body.

## Example


    #include <stdio.h>

    static inline int add(int a, int b)
    {
        return a + b;
    }

    int main()
    {
        int result = add(5, 3);
        printf("Sum = %d", result);

        return 0;
    }

## Inline and ordinary functions

| Aspect | Behavior |
| --- | --- |
| Optimization | Either may be inlined |
| Code size | Inlining can increase size |
| Type checking | Both use normal function types |

## Inline and macros

| Inline function | Function-like macro |
| --- | --- |
| Type checked | Text substitution |
| Arguments evaluated once per call | Arguments may be evaluated multiple times |
| Normal scope | Preprocessor scope |

> [!NOTE]
> `static inline` is convenient for header helpers. External `inline` definitions have C linkage rules that may require a separate external definition.

<!-- nav:start -->

---

**Step 12 of 45** · ⬅️ [Recursion](recursion.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Nested functions (GCC)](nested_functions.md) ➡️

<!-- nav:end -->
