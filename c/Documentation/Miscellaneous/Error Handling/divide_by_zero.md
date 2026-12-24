# C Program to Handle Divide by Zero

C has no built-in try/catch exception mechanism. Programs can handle errors by checking conditions and return values. Signal handling is available for certain exceptional events, including `SIGFPE` on implementations that raise it.

## Manually Checking Before Division

The most common approach checks the divisor before performing division.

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

**Output**

```text
Error: Division by zero
```

The program checks `b` before evaluating `a / b`.

> [!WARNING]
> Integer division by zero has undefined behavior in C. Floating-point behavior depends on the implementation and floating-point environment. Do not rely on a signal being raised for division by zero.

## Using Signal Handling

The `signal()` function can register a handler for `SIGFPE`. A platform may raise this signal for certain arithmetic faults. The following example explicitly raises the signal to demonstrate the handler without performing an invalid division.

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

**Example output**

```text
Arithmetic signal received
```

The handler records the event using a `volatile sig_atomic_t` flag. The main program reports it after the handler returns from the explicit `raise()` call.

> [!CAUTION]
> Signal handlers have strict limits on what they may do. Avoid calling `printf()` from an asynchronous signal handler. Returning from a handler for a computational fault may have undefined behavior. Do not assume `longjmp()` provides portable recovery.

### Floating-Point Exceptions

On implementations that support the floating-point environment, `<fenv.h>` provides `feclearexcept()` and `fetestexcept()` to clear and test floating-point exception flags such as `FE_DIVBYZERO` where supported. These flags do not necessarily generate `SIGFPE`. Compiler support for floating-point environment access also matters.

## Best Practices

- Check whether the divisor is zero before division.
- Prefer manual validation for expected input errors.
- Reserve signal handling for cases where the platform and application require it.
- Display meaningful error messages.
- Avoid relying on undefined behavior to detect errors.
