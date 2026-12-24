# String Functions in C

Most functions below are declared in `<string.h>`. Strings must be null-terminated.

| Function | Purpose |
| --- | --- |
| `strlen()` | Length excluding `\0` |
| `strcpy()` | Copy including terminator |
| `strncpy()` | Copy up to `n` characters, padding if shorter |
| `strcat()` | Append a string |
| `strncat()` | Append at most `n` source characters |
| `strcmp()`, `strncmp()` | Compare strings or prefixes |
| `strchr()`, `strrchr()` | Find first or last character |
| `strstr()` | Find a substring |
| `sprintf()` | Format into a buffer; declared in `<stdio.h>` |
| `strtok()` | Split a mutable string into tokens |

## Copy and append

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char src[] = "Hello";
    char dest[20];

    // Copies the first four characters to dest
    strcpy(dest, src);
    printf("%s", dest);
    return 0;
}
```

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char src[] = "Hello";
    char dest[20];

    // Copies the first four characters to dest
    strncpy(dest, src, 4);
    dest[4] = '\0';
    printf("%s", dest);
    return 0;
}
```

> [!WARNING]
> Ensure destination capacity includes the terminator. `strncpy()` may leave the result unterminated. `strncat()` still requires space for the existing string and terminator.

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s1[30] = "Hello, ";
    char s2[] = "Geeks!";

    // Appends "Geek" to "Hello, "
    strcat(s1, s2);
    printf("%s", s1);
    return 0;
}
```

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s1[30] = "Hello, ";
    char s2[] = "Geeks!";

    // Appends "Geek" to "Hello, "
    strncat(s1, s2, 4);
    printf("%s", s1);
    return 0;
}
```

## Compare and search

`strcmp()` returns negative, zero or positive for less than, equal or greater than.

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s1[] = "Apple";
    char s2[] = "Applet";

    // Compare two strings
    // and print result
    int res = strcmp(s1, s2);
    if (res == 0)
        printf("s1 and s2 are same");
    else if (res < 0)
        printf("s1 is lexicographically "
                "smaller than s2");
    else
        printf("s1 is lexicographically "
               "greater than s2");
    return 0;
}
```

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s1[] = "Apple";
    char s2[] = "Applet";

    // Compare two strings upto
    // 4 characters and print result
    int res = strncmp(s1, s2, 4);
    if (res == 0)
        printf("s1 and s2 are same");
    else if (res < 0)
        printf("s1 is lexicographically "
                "smaller than s2");
    else
        printf("s1 is lexicographically "
        "greater than s2");
    return 0;
}
```

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s[] = "Hello, World!";

    // Finding the first occurrence of 'o' in string s
    char *res = strchr(s, 'o');
    if (res != NULL)
        printf("Character found at: %td index", res - s);
    else
        printf("Character not found");
    return 0;
}
```

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s[] = "Hello, World!";

    // Finding the last occurrence of 'o' is string s
    char *res = strrchr(s, 'o');

    if (res != NULL)
        printf("Character found at: %td index", res - s);
    else
        printf("Character not found\n");
    return 0;
}
```

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s[] = "Hello, Geeks!";

    // Find the occurrence of "Geeks" in string s
    char *pos = strstr(s, "Geeks");

    if (pos != NULL)
        printf("Found");
    else
        printf("Not Found");
    return 0;
}
```

## Format and tokenize

Prefer `snprintf()` with a buffer size and check its return value. `strtok()` modifies its input.

```c
#include <stdio.h>

int main(void) {
    char s[50];
    int n = 10;

    // Output formatted string into string buffer s
    sprintf(s, "The value is %d", n);
    printf("%s", s);
    return 0;
}
```

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s[] = "Hello, Geeks, C!";

    // Initializing tokens
    char *t = strtok(s, ", ");

    // Printing rest of the tokens
    while (t != NULL) {
        printf("%s\n", t);
        t = strtok(NULL, ", ");
    }
    return 0;
}
```

## Length

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char s[] = "Gfg";

    // Finding and printing length of string s
    printf("%zu", strlen(s));
    return 0;
}
```

<!-- nav:start -->

---

**Step 17 of 45** · ⬅️ [Strings](strings.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Pointers](../Pointers/pointers.md) ➡️

<!-- nav:end -->
