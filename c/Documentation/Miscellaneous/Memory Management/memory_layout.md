# Memory Layout of C Programs

The memory layout of a program describes how its data and code are stored during execution. Understanding this layout helps with debugging, performance analysis, and identifying problems such as memory leaks and invalid accesses.

A typical process includes code, data, heap, and stack regions. The exact layout depends on the operating system, executable format, compiler, and runtime.

## 1. Text Segment

The text or code segment typically stores executable instructions, including the program's functions. It is usually read-only and executable. Its size depends on the compiled instructions.

## 2. Data Segment

Global and static variables have storage duration spanning the program's execution. On many systems, nonzero-initialized variables are placed in the initialized data segment and zero-initialized variables in BSS.

### Initialized Data Segment

Global and static variables with nonzero initial values are commonly stored in the initialized data segment.

```c
#include <stdio.h>

int globalVar = 10;
char message[] = "Hello";

int main(void) {
    static int staticVar = 20;
    printf("Global variable: %d\n", globalVar);
    printf("Static variable: %d\n", staticVar);
    printf("Message: %s\n", message);
    return 0;
}
```

**Output**

```text
Global variable: 10
Static variable: 20
Message: Hello
```

### Uninitialized Data Segment (BSS)

BSS commonly holds global and static variables that are zero-initialized, including those declared without an explicit initializer. C guarantees zero initialization for these objects.

```c
#include <stdio.h>

int globalVar;
char message[50];

int main(void) {
    static int staticVar;
    globalVar = 10;
    staticVar = 20;
    snprintf(message, sizeof message, "Hello BSS");
    printf("Global variable: %d\n", globalVar);
    printf("Static variable: %d\n", staticVar);
    printf("Message: %s\n", message);
    return 0;
}
```

**Output**

```text
Global variable: 10
Static variable: 20
Message: Hello BSS
```

## 3. Heap Segment

The heap is used for dynamic memory allocation. Functions such as `malloc()`, `realloc()`, and `free()` manage allocated storage. Allocations may come from multiple regions, depending on the implementation.

```c
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(10 * sizeof *ptr);
    if (ptr == NULL) {
        return 1;
    }
    free(ptr);
    return 0;
}
```

> [!WARNING]
> Check allocation results before accessing memory and release allocated storage when it is no longer needed.

## 4. Stack Segment

The stack commonly holds automatic local variables and information associated with function calls, such as return addresses. Compilers may keep some values in registers or optimize them away. On many systems the stack grows toward lower addresses.

```c
void func(void) {
    int local_var = 10;
    (void)local_var;
}

int main(void) {
    func();
    return 0;
}
```

> [!NOTE]
> C does not require a particular stack or heap layout. Modern systems may use address space randomization, separate mappings, and guard pages.

## Practical Examples

The `size` command available with GNU tools, including many MinGW installations, reports section sizes in a binary. The following figures are examples from one build environment. Results vary with the toolchain, platform, and optimization settings.

### 1. A Simple C Program

```c
#include <stdio.h>

int main(void) {
    return 0;
}
```

**Build and inspect**

```sh
gcc memory-layout.c -o memory-layout
size memory-layout
```

**Example output**

```text
text  data  bss  dec   hex  filename
960   248   8    1216  4c0  memory-layout
```

### 2. Add a Global Variable

```c
int global;

int main(void) {
    return 0;
}
```

**Example output from `size`**

```text
text  data  bss  dec   hex  filename
960   248   12   1220  4c4  memory-layout
```

### 3. Add a Static Variable

```c
int global;

int main(void) {
    static int i;
    return 0;
}
```

**Example output from `size`**

```text
text  data  bss  dec   hex  filename
960   248   16   1224  4c8  memory-layout
```

### 4. Initialize the Static Variable

```c
int global;

int main(void) {
    static int i = 100;
    return 0;
}
```

**Example output from `size`**

```text
text  data  bss  dec   hex  filename
960   252   12   1224  4c8  memory-layout
```

### 5. Initialize the Global Variable

```c
int global = 10;

int main(void) {
    static int i = 100;
    return 0;
}
```

**Example output from `size`**

```text
text  data  bss  dec   hex  filename
960   256   8    1224  4c8  memory-layout
```

> [!TIP]
> Unused variables can be optimized away. Inspect the generated binary with the same compiler settings when comparing builds.

## Example to Verify the Memory Layout

This example prints addresses of global, static-storage, dynamically allocated, and local objects. Compare the addresses on your own system to explore its layout.

```c
#include <stdio.h>
#include <stdlib.h>

int gvar = 66;
const int cgvar = 1010;
int ugvar;

void foo(void) {
    int lvar = 1;
    printf("Address of lvar:\t%p\n", (void *)&lvar);
}

int main(void) {
    int *hvar = malloc(sizeof *hvar);
    if (hvar == NULL) {
        return 1;
    }

    printf("Address of cgvar:\t%p\n", (void *)&cgvar);
    printf("Address of gvar:\t%p\n", (void *)&gvar);
    printf("Address of ugvar:\t%p\n", (void *)&ugvar);
    printf("Address of hvar:\t%p\n", (void *)hvar);
    foo();
    free(hvar);
    return 0;
}
```

Function addresses may also be inspected with a debugger. Object pointer formatting with `%p` is portable after conversion to `void *`; conversion of a function pointer to `void *` is not guaranteed by ISO C.

> [!IMPORTANT]
> Addresses vary between executions. A single run does not establish a portable ordering of memory regions.

## Memory Leak in C

A memory leak occurs when dynamically allocated memory is no longer needed but is not released. C programs commonly use stack storage for automatic variables and heap storage for dynamic allocations.

In C, memory allocated with `malloc()` or `calloc()` is released with `free()`. In C++, pair `new` with `delete` and `new[]` with `delete[]`.

Memory leaks can degrade performance and may eventually exhaust memory in long-running applications such as servers.

### Example of a Memory Leak

The following example allocates memory using `malloc()` and deliberately omits the call to `free()`.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *ptr = malloc(5 * sizeof *ptr);
    if (ptr == NULL) {
        printf("Memory allocation failed.\n");
        return 1;
    }

    ptr[0] = 10;
    ptr[1] = 20;
    printf("Values: %d %d\n", ptr[0], ptr[1]);

    // free(ptr);  // Omitted to demonstrate a memory leak
    return 0;
}
```

**Output**

```text
Values: 10 20
```

The allocation is never released explicitly. Many operating systems reclaim process memory at termination, but repeated leaks in a running program can accumulate.

> [!WARNING]
> In normal code, call `free(ptr)` when the allocation is no longer needed.

### Common Causes of Memory Leaks

- Forgetting to release allocated memory with `free()` in C or the corresponding `delete` or `delete[]` in C++.
- Overwriting a pointer or letting it go out of scope before freeing the allocation it references, when no other pointer can access it.
- Repeatedly losing allocations in long-running applications, increasing memory usage over time.

### Best Practices to Avoid Memory Leaks

- Release dynamically allocated memory when it is no longer required.
- Avoid overwriting the last pointer to an allocation before freeing it. Ensure each allocation has a corresponding release when its lifetime ends.
- In C++, prefer appropriate smart pointers such as `std::unique_ptr` and `std::shared_ptr` for automatic ownership management. Tools such as Valgrind can help detect leaks.

### Consequences of Memory Leaks

Memory leaks can affect the performance, stability, and reliability of an application, especially in long-running programs.

- Leaks gradually consume available memory, reducing the memory available to other processes.
- Excessive memory usage can slow the application and degrade system performance.
- Continued accumulation can cause allocation failures or out-of-memory errors and crashes.
- Long-running applications such as servers may become unstable or unresponsive.
