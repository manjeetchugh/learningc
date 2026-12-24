# Division by Zero in C

Check the divisor before dividing. Integer division by zero is undefined behavior.

## Validate the divisor

```c
#include <stdio.h>

int main(void) {
    float a = 10.0f, b = 0.0f;

    if (b == 0.0f) {
        fprintf(stderr, "Error: Division by zero\n");
        return 1;
    }

    float result = a / b;
    printf("%f\n", result);
    return 0;
}
```

## Arithmetic signals

Some platforms raise `SIGFPE` for arithmetic faults. This example raises it explicitly.

```c
#include <signal.h>
#include <stdio.h>

volatile sig_atomic_t received = 0;

void handle_fpe(int sig) {
    (void)sig;
    received = 1;
}

int main(void) {
    if (signal(SIGFPE, handle_fpe) == SIG_ERR) {
        fprintf(stderr, "Could not register signal handler\n");
        return 1;
    }

    if (raise(SIGFPE) != 0) {
        fprintf(stderr, "Could not raise signal\n");
        return 1;
    }

    if (received) {
        fprintf(stderr, "Arithmetic signal received\n");
        return 1;
    }
    return 0;
}
```

> [!CAUTION]
> Signal handlers have restricted operations. Record a `volatile sig_atomic_t` flag and report from normal code. Returning from a computational fault handler may be undefined.

## Floating-point exceptions

Where supported, `<fenv.h>` provides `feclearexcept()` and `fetestexcept()` for flags such as `FE_DIVBYZERO`. Behavior depends on the implementation and environment. Flags need not produce `SIGFPE`.

<!-- nav:start -->

---

**Step 39 of 45** · ⬅️ [Cleanup with goto](goto_exception_handling.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Variadic functions](../../Advanched%20Concepts/variadic_functions.md) ➡️

<!-- nav:end -->
