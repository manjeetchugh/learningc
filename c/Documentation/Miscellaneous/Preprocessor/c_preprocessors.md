# C Preprocessors

The C preprocessor processes source code before compilation. It handles macro expansion, header inclusion, and conditional compilation, then passes the resulting source to the compiler.

It supports directives such as `#define`, `#undef`, `#include`, `#if`, `#ifdef`, `#ifndef`, `#pragma`, `#error`, and `#line`.

## Working of the C Preprocessor

The source file is first processed by the preprocessor. It expands macros, includes header contents, and processes conditional directives. The resulting preprocessed source is then sent to the compiler.

## Types of C Preprocessor Directives

### 1. Macros

Macros define constants or substitutions that expand during preprocessing.

- `#define` creates a macro.
- `#undef` removes a previously defined macro.

**Syntax**

```c
#define token replacement_text
#undef token
```

`token` is the macro name and `replacement_text` is the text substituted during expansion.

```c
#include <stdio.h>

#define LIMIT 5

int main(void) {
    for (int i = 0; i < LIMIT; i++) {
        printf("%d\n", i);
    }
    return 0;
}
```

**Output**

```text
0
1
2
3
4
```

Before compilation, the preprocessor replaces `LIMIT` with its replacement text, `5`.

> [!NOTE]
> A macro definition ends at the end of the directive line. A semicolon in the definition becomes part of the replacement text.

C also provides predefined macros such as `__FILE__`, `__LINE__`, `__DATE__`, and `__TIME__` for source and translation information.

The following example illustrates removing a macro.

```c
#include <stdio.h>

#define LIMIT 5
#undef LIMIT

int main(void) {
    /* LIMIT is no longer defined here. */
    return 0;
}
```

> [!WARNING]
> If the loop condition used `i < LIMIT` after `#undef LIMIT`, the compiler would diagnose the undeclared identifier.

### 2. Macros with Arguments

Function-like macros accept arguments and substitute them into replacement text during preprocessing.

**Syntax**

```c
#define MACRO_NAME(arg1, arg2) replacement_text
```

```c
#include <stdio.h>

#define AREA(l, b) ((l) * (b))

int main(void) {
    int a = 10, b = 5;
    printf("%d", AREA(a, b));
    return 0;
}
```

**Output**

```text
50
```

`AREA(a, b)` expands to `((a) * (b))`. The resulting expression is evaluated according to normal C rules.

> [!CAUTION]
> Parenthesize macro parameters and the full expression where appropriate. Arguments may be evaluated more than once in some macros, so avoid arguments with side effects unless the expansion is understood.

### 3. File Inclusion

The `#include` directive includes content from a header or other file. It supports system and user-defined headers and helps organize reusable code.

**Syntax**

```c
#include <file_name>
#include "filename"
```

The angle-bracket form searches implementation-defined system locations. The quoted form typically searches a location associated with the including file first, then uses the system search path.

```c
#include <stdio.h>

int main(void) {
    printf("Hello World");
    return 0;
}
```

**Output**

```text
Hello World
```

### 4. Conditional Compilation

Conditional compilation selects which source lines are included based on preprocessor conditions. It is commonly used for platform-specific code, debugging, and optional features.

Directives include `#if`, `#ifdef`, `#ifndef`, `#elif`, `#else`, and `#endif`.

**Syntax**

```c
#if condition
    /* Code */
#elif other_condition
    /* Alternative code */
#else
    /* Default code */
#endif
```

The `#endif` directive closes a conditional started by `#if`, `#ifdef`, or `#ifndef`.

```c
#include <stdio.h>

#define PI 3.14159

int main(void) {
#ifdef PI
    printf("PI is defined\n");
#elif defined(SQUARE)
    printf("Square is defined\n");
#else
#error "Neither PI nor SQUARE is defined"
#endif

#ifndef SQUARE
    printf("Square is not defined");
#else
    printf("Square is defined");
#endif

    return 0;
}
```

**Output**

```text
PI is defined
Square is not defined
```

Since `PI` is defined, the first branch is selected. The second conditional checks whether `SQUARE` is undefined.

### 5. Other Directives

#### #pragma

The `#pragma` directive supplies instructions to the implementation, such as compiler-specific settings for warnings or alignment. Support and behavior depend on the compiler. Standard C also specifies certain pragmas.

#### #error

The `#error` directive requires a diagnostic with a custom message. It is commonly used in conditional compilation to reject unsupported configurations.

```c
#error "Error message"
```

#### #line

The `#line` directive changes the presumed line number and optionally the filename used in diagnostics and predefined macros. It is useful for code generators.

```c
#line 100 "generated.c"
```

## Important Points About C Preprocessors

- Preprocessor directives begin with `#`, allowing leading whitespace.
- They are processed before the later stages of compilation.
- Directives generally do not need a terminating semicolon.
- They can modify the source seen by the compiler.
- Common uses include constants, reusable substitutions, header inclusion, and conditional code selection.
