# Internal Linkage and External Linkage in C

Linkage determines whether declarations of an identifier refer to the same object or function across a program. Scope controls where an identifier is visible. Linkage controls how declarations are connected.

A source file and its included headers form a translation unit. In a multi-file program, translation units are compiled separately and the linker combines the resulting object files. C has three kinds of linkage, internal, external, and no linkage.

## Internal Linkage

An identifier with internal linkage refers to the same entity within its translation unit. It cannot be referenced by that name from another translation unit. File-scope `static` is commonly used to give an object or function internal linkage.

```c
#include <stdio.h>

static int count = 10;

int main(void) {
    printf("%d", count);
    return 0;
}
```

**Output**

```text
10
```

**Syntax**

```c
static data_type identifier;
```

The location of an object in memory depends on the implementation. File-scope static objects commonly reside in initialized data or BSS.

## External Linkage

An identifier with external linkage can refer to the same entity across translation units. File-scope object definitions without `static` generally have external linkage, as do function definitions without `static`.

The `extern` keyword can declare an object defined elsewhere. Such a declaration commonly appears in a header shared by multiple source files.

```c
#include <stdio.h>

int count = 10;

int main(void) {
    printf("%d", count);
    return 0;
}
```

**Output**

```text
10
```

**Declaration syntax**

```c
extern data_type identifier;
```

For example, one source file can define the object and another can declare it.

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
> An `extern` declaration can inherit internal linkage from a visible prior declaration. A declaration with an initializer is a definition even if it uses `extern`.

## No Linkage

Identifiers with no linkage do not connect declarations across scopes or translation units. Local variables and function parameters generally have no linkage. A block-scope `static` variable also has no linkage, despite its static storage duration.

```c
#include <stdio.h>

int main(void) {
    int count = 10;
    printf("%d", count);
    return 0;
}
```

**Output**

```text
10
```

**Syntax**

```c
data_type identifier;
```

## Internal vs External Linkage

| Internal linkage | External linkage |
| --- | --- |
| Restricted to the same translation unit | Can connect declarations in multiple translation units |
| Commonly specified with file-scope `static` | Commonly declared across files with `extern` |
| Useful for file-specific objects and functions | Useful for sharing objects and functions between files |
| `static int x;` | `extern int x;` |

> [!IMPORTANT]
> Scope, linkage, and storage duration describe different properties. For example, a local static variable retains its value for the program's lifetime while its name has block scope and no linkage.
