# C Cheatsheet

Quick reference for types, operators, functions, memory, I/O and common algorithms.

## Types and formats

| Type | `printf` | `scanf` |
| --- | --- | --- |
| `int` | `%d` | `%d` |
| `unsigned int` | `%u` | `%u` |
| `long` / `long long` | `%ld` / `%lld` | `%ld` / `%lld` |
| `float` | `%f` | `%f` |
| `double` | `%f` | `%lf` |
| `long double` | `%Lf` | `%Lf` |
| `char` | `%c` | `%c` |
| Character buffer | `%s` | `%s` with a width limit |
| `size_t` | `%zu` | `%zu` |
| `ptrdiff_t` | `%td` | `%td` |
| Object pointer | `%p` with `void *` | `%p` with `void **` |

- Integer formats also include `%i`, `%o`, `%x` and `%X`. In input, `%i` detects the base from the prefix.
- Length modifiers include `hh`, `h`, `l`, `ll`, `j`, `z` and `t`.
- Floating formats include `%e`, `%g` and `%a`. Uppercase variants change the notation.
- Width sets a minimum output field size. Precision controls floating digits or limits string output. `-`, `+` and `0` adjust alignment, sign and padding.
- `scanf` expects addresses of destination objects. Check its assignment count. Whitespace before `%c` skips leading whitespace.
- Sizes vary by implementation. `sizeof(char)` is always 1 byte. `float` arguments promote to `double` in variadic calls.

## Escape sequences

| Sequence | Meaning |
| --- | --- |
| `\n`, `\t` | Newline, horizontal tab |
| `\r`, `\b` | Carriage return, backspace |
| `\a`, `\f`, `\v` | Alert, form feed, vertical tab |
| `\\`, `\"`, `\'` | Backslash, double quote, single quote |
| `\0` | Null character |

Terminal display of control characters varies.

## Syntax, variables and operators

- End declarations and expression statements with `;`. Control-flow headers do not need a trailing semicolon.
- Identifiers are case-sensitive. Avoid keywords and reserved underscore-prefixed names.
- Initialization supplies the first value; assignment changes an existing object. Uninitialized automatic objects can have indeterminate values.
- `const` qualifies an object. `#define` substitutes tokens before compilation. A C `const` object is not generally an integer constant expression.
- `sizeof` returns `size_t`. Its operand is usually not evaluated, with exceptions involving variable-length arrays.

| Operator group | Operators |
| --- | --- |
| Arithmetic | `+`, `-`, `*`, `/`, `%` |
| Comparison | `==`, `!=`, `<`, `<=`, `>`, `>=` |
| Logical | `&&`, `\|\|`, `!` |
| Bitwise | `&`, `\|`, `^`, `~`, `<<`, `>>` |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=`, `%=` |
| Increment | `++`, `--` |
| Conditional | `?:` |
| Access | `.`, `->`, `[]`, `&`, `*` |

- Integer division truncates toward zero. Check divisors before division or remainder.
- Logical AND and OR short-circuit. Prefix and postfix increment yield different values.
- Implicit conversions can lose precision. Cast deliberately; casting after integer division cannot recover the fraction.

## Control flow and loops

- `if` and `else` select branches. `switch` selects integral or enum cases. Without `break`, execution can fall through.
- `for` groups initialization, condition and update. `while` tests before the body. `do`–`while` tests afterward and ends with a semicolon.
- `break` exits the nearest loop or switch. `continue` advances the nearest loop to its next iteration.
- Count digits by repeated integer division by the base. Extract digits with remainder.
- Factorial multiplies successive positive integers; zero factorial is one. Check overflow.
- Validate dates against month lengths and leap years. Check all three pairwise inequalities for triangles.
- Check equality when comparing numbers. Guard division by zero and use floating-point division for fractional results.
- Fibonacci iteration keeps two prior terms. Armstrong checks sum each digit raised to the digit count.
- Apply tiered charges per range of days. Validate input before accumulating.

## Functions and scope

- Declare functions before use. A definition supplies the body. Use `void` for no parameters in traditional C declarations.
- C passes all arguments by value. Pass a pointer to modify the caller's object. Use pointers to `const` for read-only access.
- Recursion needs a base case and progress toward it. Deep recursion can exhaust the stack.
- `inline` does not guarantee inlining. `static inline` is useful for header helpers.
- Standard C defines functions at file scope. GCC nested functions are an extension; their pointers must not outlive the enclosing call.

| Storage or linkage | Key point |
| --- | --- |
| Automatic | Block lifetime for ordinary locals |
| Block `static` | Retains value for the program's lifetime |
| File `static` | Internal linkage |
| `extern` | Declares an entity that may be defined elsewhere |
| `register` | Compiler may ignore the hint; address-taking is prohibited |

Scope, linkage and storage duration are distinct.

## Arrays, strings and pointers

- Arrays are contiguous and zero-indexed. Partial initializers zero the remaining elements. Automatic uninitialized arrays have indeterminate values.
- Element count is array size in bytes divided by element size. This works on arrays, not pointer parameters.
- Multidimensional arrays use row-major order. Function parameters need the trailing dimensions to determine stride.
- A C string ends in `\0`. Reserve space for the terminator. String literals must not be modified.
- `fgets` reads bounded lines and may retain the newline. Bounded `scanf` string input stops at whitespace.
- `&` takes an address. Unary `*` dereferences. A pointer to a pointer can update the caller's pointer.
- Pointer offsets count elements. Subtract or order pointers within the same array; never dereference one past its end.
- `void *` holds an object pointer. Convert to a suitable object pointer before dereferencing.
- Function pointers require compatible signatures. Use them for callbacks or dispatch. Standard C disallows function-pointer arithmetic.
- Check pointer lifetime as well as nullness. Freed or uninitialized pointers cannot be safely dereferenced.

## String library · `<string.h>`

| Function | Purpose |
| --- | --- |
| `strlen` | Length excluding terminator |
| `strcpy` / `strcat` | Copy / append; destination must have capacity |
| `strncpy` | Bounded copy with padding; may omit terminator |
| `strncat` | Append at most the specified source count |
| `strcmp` / `strncmp` | Compare strings / prefixes; inspect result sign |
| `strchr` / `strrchr` | Find first / last character |
| `strstr` | Find substring |
| `strtok` | Tokenize mutable input; maintains state |

Use `snprintf` for bounded formatting and check its return value.

## Structures, unions and enums

- `struct` groups members. Use `.` for objects and `->` for pointers. Assignment copies pointer members shallowly.
- Designated initializers name members. Omitted members in an initializer are zero-initialized.
- Padding affects `sizeof`. Packing is implementation-specific and can affect alignment.
- `union` members share storage. Track the intended member with a tag.
- `enum` names integer constants. Values increment from the preceding value unless specified.
- `typedef` creates a type alias. Bit-field layout depends on the implementation.

## Memory management

| Function | Purpose |
| --- | --- |
| `malloc` | Allocate uninitialized bytes |
| `calloc` | Allocate zeroed bytes |
| `realloc` | Resize; may move the allocation |
| `free` | Release allocated storage |

- Check allocation results. For nonzero sizes, failed `realloc` leaves the original allocation intact. Use a temporary pointer.
- Free each allocation once. For separately allocated rows, free rows before the pointer array.
- Typical regions include text, data, BSS, heap and stack. Layout is implementation-dependent.
- Avoid leaks, dangling pointers and pointers to expired locals.

## Streams and file descriptors

| Operation | Stream API | POSIX descriptor API |
| --- | --- | --- |
| Open | `fopen` | `open` / `creat` |
| Read | `fgetc` / `fgets` / `fscanf` / `fread` | `read` |
| Write | `fputc` / `fputs` / `fprintf` / `fwrite` | `write` |
| Close | `fclose` | `close` |
| Position | `fseek` / `rewind` | `lseek` |

- Stream modes `r`, `w` and `a` read, truncate and append respectively. `+` enables updating; `b` selects binary mode.
- Check open results. `feof` becomes set after a read attempts past the end. Use `ferror` to distinguish errors.
- Store `fgetc` results in `int`. Check complete-element counts from `fread` and `fwrite`.
- Follow flushing and positioning rules when switching direction on update streams. Check close failures after writing.
- Raw structure files depend on padding, type sizes and byte order.
- Descriptor 0 is standard input, 1 standard output, 2 standard error. Reads and writes may be partial.
- Separate `open` calls normally have independent offsets. `EINTR` may require retrying an interrupted operation.
- `creat` and `O_TRUNC` can erase existing contents. `O_CREAT` needs a mode. `O_EXCL` with `O_CREAT` prevents replacing an existing file.

## Errors and signals

- Check return values first. Read `errno` only when the API documents it as meaningful.
- `perror` reports the current error; `strerror` describes a supplied error code.
- Shared `goto` cleanup labels must be in the same function. Initialize resources before jumps.
- Integer division by zero is undefined. Floating-point exception flags need not raise `SIGFPE`.
- Signal handlers have restricted operations. Use `volatile sig_atomic_t` for a simple flag and perform I/O outside the handler.
- `SIGKILL` and `SIGSTOP` cannot be caught, blocked or ignored on POSIX.

## Preprocessor and language tools

- `#include` shares declarations. Use include guards for custom headers.
- `#define` expands tokens; `#undef` removes a macro. Parenthesize macro parameters and the full expression.
- Function-like macros may evaluate arguments repeatedly. Avoid side effects in arguments.
- `#if`, `#ifdef`, `#ifndef`, `#elif`, `#else` and `#endif` control conditional compilation.
- `#pragma` is implementation-dependent. `#error` requires a diagnostic. `#line` changes presumed source locations.
- C11 `_Generic` selects by type without evaluating its controlling expression. Association types must be distinct.
- Variadic functions use `va_list`, `va_start`, `va_arg` and `va_end`. Respect argument counts and default promotions.

## Headers

| Header | Provides |
| --- | --- |
| `<stdio.h>` | Streams and formatted I/O |
| `<stdlib.h>` | Allocation, conversion and process utilities |
| `<string.h>` | String and byte operations |
| `<math.h>` | Mathematical functions |
| `<limits.h>`, `<float.h>` | Numeric limits |
| `<stddef.h>`, `<stdint.h>`, `<inttypes.h>` | Common types, fixed-width integers and format macros |
| `<errno.h>`, `<assert.h>` | Error codes and assertions |
| `<ctype.h>` | Character classification and conversion |
| `<time.h>` | Calendar and processor time |
| `<stdarg.h>`, `<signal.h>` | Variadic arguments and signals |

## Time and concurrency

- `time` obtains calendar time. `localtime` and `gmtime` convert it. `difftime` returns seconds.
- `strftime` formats calendar components. `clock` measures processor time; scale by `CLOCKS_PER_SEC`.
- `struct tm` uses zero-based months and years since 1900.
- Pthreads use `pthread_create` and `pthread_join`. Compare IDs with `pthread_equal`. Check return codes.
- Mutexes protect shared state. Condition variables require a predicate loop. Semaphores count resources.
- Unsynchronized conflicting accesses can be data races. Use consistent lock ordering to avoid deadlocks.
- Cancellation is a request. Deferred cancellation acts at cancellation points; clean up held resources.

## Socket fundamentals

- TCP is an ordered byte stream. UDP preserves datagram boundaries without delivery guarantees.
- Server lifecycle: `socket`, `bind`, `listen`, `accept`. Client lifecycle: `socket`, `connect`.
- `send` and `recv` may transfer partial messages. Define framing and close descriptors when finished.

## Practice formulas and checks

| Topic | Rule |
| --- | --- |
| Rectangle area | Length × width |
| Circle area | π × radius² |
| Simple interest | Principal × rate × time ÷ 100 |
| Leap year | Divisible by 4, except centuries unless divisible by 400 |
| Quadratic roots | Discriminant is b² − 4ac; its sign determines root type. Require nonzero a |
| Triangle validity | Positive sides; each pair must sum to more than the third |
| Temperature | Fahrenheit = Celsius × 9/5 + 32; Kelvin = Celsius + 273.15 |
| Profit or loss | Selling price minus cost price; sign determines result |
| Century year | Divisible by 100 |
| Parity | Remainder modulo 2 determines evenness |
| Comparisons | Handle equality explicitly when ordering values |

Validate conversion counts and input ranges. Use floating-point division where needed. Check arithmetic overflow in repeated products and sums.

<!-- nav:start -->

---

🏠 [All topics](../README.md) · 🗒️ **Cheatsheet**

<!-- nav:end -->
