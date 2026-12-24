# Recursion in C

A recursive function calls itself. Define a base case and make each call progress toward it.

```c
#include <stdio.h>

void rec(int n) {
    // Base Case
    if (n == 6) return;
    
    printf("Recursion Level %d\n", n);
    rec(n + 1);
}

int main() {
    rec(1);
    return 0;
}
```

## Call stack

Each active call typically uses a stack frame. Frames are released as calls return. Multiple recursive calls can form a tree.

```c
#include <stdio.h>

void f(int n) {
    printf("F(%d)'s Stack Frame Pushed\n", n);
    
    if (n > 1) {
        f(n - 1);
        f(n - 1);
    }
    
    printf("F(%d)'s Stack Frame Removed\n", n);
}

int main() {
    f(3);
    return 0;
}
```

> [!WARNING]
> Deep or infinite recursion can exhaust the stack. Consider iteration when depth may be large.

## Uses

Tree traversal, divide-and-conquer algorithms and naturally recursive data structures. Recursion can simplify code but adds call and stack overhead.

<!-- nav:start -->

---

**Step 11 of 45** · ⬅️ [Parameter passing](parameters.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Inline functions](inline_functions.md) ➡️

<!-- nav:end -->
