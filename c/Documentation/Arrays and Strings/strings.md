# Strings in C

A string in C is a sequence of characters stored in a character array and terminated by the null character '`\0`'. Since C does not provide a built-in string data type, strings are represented using `char` arrays.

The null character '`\0`' indicates the end of the string and helps string functions determine where the string ends.

Strings are stored as arrays of `char`, allowing each character to be accessed and modified using its index.

```c
#include <stdio.h>

int main(void) {
    // Declaring and initializing a string
    char str[] = "Geeks";

    // Printing the string
    printf("The string is: %s\n", str);

    return 0;
}
```

**Output**

```text
The string is: Geeks
```

### Explanation

```c
char str[] = "Geeks";
```

This line declares a character array `str` and initializes it with the string "Geeks". Internally, this creates an array like the following.

```c
{'G', 'e', 'e', 'k', 's', '\0'}
```

The null character '`\0`' is automatically added at the end to terminate the string.

```c
printf("The string is: %s\n", str);
```

`%s` is the format specifier used to print a string. `printf` starts at the memory location of `str` and prints each character until it finds the terminating null character.

## Accessing Characters

We can access any character of a string by providing its index (position), as with an array.

```c
#include <stdio.h>

int main(void) {
    char str[] = "Geeks";

    // Access the first character of the string
    printf("%c", str[0]);
    return 0;
}
```

**Output**

```text
G
```

## Update

Individual characters in a string can be modified using their index, such as `str[0] = 'h'`. The entire string can be updated using functions like `strcpy()`, provided the new string fits within the allocated array size, including the null terminator.

```c
#include <stdio.h>

int main(void) {
    char str[] = "Geeks";

    // Update the first character of the string
    str[0] = 'R';
    printf("%c", str[0]);
    return 0;
}
```

**Output**

```text
R
```

## String Length

To find the length of a string in C, count the characters until the null terminator '`\0`' is reached. This is commonly done using the `strlen()` function from the C standard library.

```c
#include <stdio.h>
#include <string.h>

int main(void) {
    char str[] = "Geeks";

    printf("%zu", strlen(str));
    return 0;
}
```

**Output**

```text
5
```

In this example, `strlen()` returns the length of "Geeks", which is 5, excluding the null character.

> [!NOTE]
> `strlen()` returns a `size_t` value, which can be printed using `%zu`.

C also provides several other useful string library functions to perform operations like copying, comparing, and concatenating strings. See the standard string functions for more details.

## String Input

String input in C allows users to enter a sequence of characters, which is stored in a character array. Different input functions can be used depending on whether whitespace needs to be read.

Functions like `scanf("%s", str)` read a single word and stop when a whitespace character is encountered.

Functions like `fgets()` can read a line, including spaces, making them suitable for sentence input.

### Using scanf()

A simple way to read a word in C is by using the `scanf()` function.

```c
#include <stdio.h>

int main(void) {
    char str[6];

    // Read a string from the user
    if (scanf("%5s", str) != 1) {
        return 1;
    }

    // Print the string
    printf("%s", str);
    return 0;
}
```

**Example input**

```text
Geeks
```

**Output**

```text
Geeks
```

In the above program, the string is taken as input using `scanf()` and is also printed. `scanf()` with `%s` stops reading input when it encounters whitespace (space, tab, or newline).

> [!WARNING]
> Specify a maximum field width when reading into a character array with `scanf()`. The example reserves one character for the null terminator.

### Using scanf() with a Scanset

We can also use `scanf()` to read strings with spaces by utilizing a scanset. A scanset allows specifying the characters to include or exclude from the input.

```c
#include <stdio.h>

int main(void) {
    char str[20];

    // Read up to 19 characters, stopping at a newline
    if (scanf("%19[^\n]", str) != 1) {
        return 1;
    }

    // Printing the read string
    printf("%s", str);
    return 0;
}
```

**Example input**

```text
Geeks For Geeks
```

**Output**

```text
Geeks For Geeks
```

### Using fgets()

To read a line, including spaces, use the `fgets()` function. Unlike `scanf()` with `%s`, `fgets()` reads spaces until it encounters a newline, reaches the buffer limit, or encounters end of input.

```c
#include <stdio.h>

int main(void) {
    char str[20];

    // Read the string, including spaces
    if (fgets(str, sizeof str, stdin) == NULL) {
        return 1;
    }

    // Display the string
    printf("%s", str);
    return 0;
}
```

**Example input**

```text
Geeks For Geeks
```

**Output**

```text
Geeks For Geeks
```

> [!NOTE]
> `fgets()` retains the newline if it fits in the buffer.

## Passing Strings to Functions

As strings are character arrays, we can pass strings to functions in the same way we pass an array to a function.

```c
#include <stdio.h>

void printStr(char str[]) {
    printf("%s", str);
}

int main(void) {
    char str[] = "GeeksforGeeks";

    // Passing a string to a function
    printStr(str);
    return 0;
}
```

**Output**

```text
GeeksforGeeks
```

## Strings and Pointers in C

A character pointer in C can store the address of the first character of a string. The string can then be accessed or traversed using pointer operations.

A pointer to the beginning of the string allows characters to be accessed one by one. Pointer arithmetic can be used to move through the string without using array indexing.

```c
#include <stdio.h>

int main(void) {
    char str[20] = "Geeks";

    // Store the starting address of the character array
    char *ptr = str;

    // Continue until the null character
    while (*ptr != '\0') {
        printf("%c", *ptr);
        ptr++;
    }
    return 0;
}
```

**Output**

```text
Geeks
```

## String Literals

Strings can also be represented using string literals, which offer a simple way to initialize strings directly in code.

A string literal is a sequence of characters enclosed in double quotes, such as "Hello World". It includes a terminating null character.

String literals are typically stored in read-only memory, and modifying them results in undefined behavior. They are commonly assigned to a `const char *` pointer to prevent accidental modification.

```c
#include <stdio.h>

int main(void) {
    // Pointer to a string literal
    const char *str = "Hello World";

    printf("%s\n", str);

    return 0;
}
```

**Output**

```text
Hello World
```

### Explanation

"Hello World" is a string literal. Its storage may be read-only.

```c
const char *str = "Hello World";
```

This creates a pointer to the string literal. Using `const` is important because string literals should not be modified.

```c
printf("%s\n", str);
```

This prints the string starting from the address stored in `str`.

> [!CAUTION]
> Attempting to modify a string literal has undefined behavior. Use a character array when the string needs to be modified.

> [!TIP]
> Use `const char *` for pointers to string literals and a character array for writable string storage.
