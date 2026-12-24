# Nested Functions in C

Standard C requires function definitions at file scope. GCC supports nested definitions as an extension.

## Invalid in standard C


    #include <stdio.h>

    int main(void) {
        void fun(void) {
            printf("GeeksForGeeks");
        }

        fun();  // Error in standard C
        return 0;
    }

## GCC extension


    #include <stdio.h>

    int main(void) {
        printf("Outer Function\n");

        void inner(void) {
            printf("Inner Function\n");
        }

        inner();
        return 0;
    }

## Scope and lifetime

A nested function can access enclosing locals. Its pointer must not outlive the enclosing function's activation. GCC may use a trampoline when taking its address.


    #include <stdio.h>

    void outer(int x) {
        int y = 10;

        void inner(void) {
            printf("%d\n", x + y);
        }

        inner();
    }

    int main(void) {
        outer(5);
        return 0;
    }

## Portable alternative

Define a file-scope helper and pass context explicitly.


    #include <stdio.h>

    void inner(void) {
        printf("Hello from inner()\n");
    }

    void outer(void) {
        inner();
    }

    int main(void) {
        outer();
        return 0;
    }

<!-- nav:start -->

---

**Step 13 of 45** · ⬅️ [Inline functions](inline_functions.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Arrays](../Arrays%20and%20Strings/arrays.md) ➡️

<!-- nav:end -->
