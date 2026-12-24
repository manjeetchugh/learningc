# C Programming 

C learning notes and examples, organized from basics to advanced.

## 📚 Table of Contents

Follow the steps in order, from basics to advanced. Each page links to the previous and next one.

<details>
<summary><b>1. Introduction to C</b></summary>

- [Introduction & History of C](#history-of-c-and-yadayada)
- [Structure of a C Program](#cutting-the-crap)
- [Head of C program](#headheader)
- [The Main Function](#main)

</details>

<details>
<summary><b>2. C Programming Fundamentals</b></summary>

<details>
<summary><b>2.1 Basic Rules and Syntax</b></summary>

- [Basic Rules and Syntax](Documentation/Basics/syntax.md)
- [Semicolon Rules](Documentation/Basics/syntax.md#statements-that-require-a-semicolon)
- [Keywords](Documentation/Basics/syntax.md#c-programming-keywords)

</details>
<details>
<summary><b>2.2 Data Types</b></summary>

- [Data Types](Documentation/Basics/data_types.md)
- [Primitive Types](Documentation/Basics/data_types.md#1-primitive-data-types)
- [Derived Types](Documentation/Basics/data_types.md#2-derived-data-types)
- [User-Defined Types](Documentation/Basics/data_types.md#3-user-defined-data-types)
- [Type Modifiers](Documentation/Basics/data_types.md#type-modifiers)
- [Type Conversion](Documentation/Basics/data_types.md#type-conversion-in-c)

</details>
<details>
<summary><b>2.3 Variables and Constants</b></summary>

- [Variables](Documentation/Variables/variables.md)
- [Scope of Variables](Documentation/Variables/variables.md#scope-of-variables-in-c)
- [Constants](Documentation/Variables/constants.md)

</details>
<details>
<summary><b>2.4 Operators</b></summary>

- [Operators](Documentation/Basics/operators.md)
- [Arithmetic Operators](Documentation/Basics/operators.md#arithmetic-operators)
- [Relational Operators](Documentation/Basics/operators.md#relational-operators)
- [Logical Operators](Documentation/Basics/operators.md#logical-operators)
- [Bitwise Operators](Documentation/Basics/operators.md#bitwise-operators)
- [Assignment Operators](Documentation/Basics/operators.md#assignment-operators)
- [Increment and Decrement](Documentation/Basics/operators.md#increment-and-decrement-operators)
- [Special Operators](Documentation/Basics/operators.md#special-operators)

</details>

</details>

<details>
<summary><b>3. Control Flow Statements</b></summary>

<details>
<summary><b>3.1 Conditional Statements</b></summary>

- [Conditional Statements](Documentation/Conditonal%20Statements/statements.md)
- [If Statement](Documentation/Conditonal%20Statements/statements.md#1-if-statement)
- [If-Else Statement](Documentation/Conditonal%20Statements/statements.md#2-if-else-statement)
- [Nested If-Else Statement](Documentation/Conditonal%20Statements/statements.md#3-nested-if-else-statement)
- [If-Else-If Ladder](Documentation/Conditonal%20Statements/statements.md#4-if-else-if-ladder)
- [Switch Statement](Documentation/Conditonal%20Statements/statements.md#5-switch-statement)
- [Ternary Operator](Documentation/Conditonal%20Statements/statements.md#6-conditional-operator-ternary)

</details>
<details>
<summary><b>3.2 Loops</b></summary>

- [Loops](Documentation/Conditonal%20Statements/loops.md)
- [For Loop](Documentation/Conditonal%20Statements/loops.md#1-for-loop)
- [While Loop](Documentation/Conditonal%20Statements/loops.md#2-while-loop)
- [Do-While Loop](Documentation/Conditonal%20Statements/loops.md#3-do-while-loop)
- [Infinite Loops](Documentation/Conditonal%20Statements/loops.md#4-infinite-loops)
- [Break Statement](Documentation/Conditonal%20Statements/loops.md#break-statement)
- [Continue Statement](Documentation/Conditonal%20Statements/loops.md#continue-statement)

</details>

</details>

<details>
<summary><b>4. Functions</b></summary>

- [Functions in C](Documentation/Functions/functions.md)
- [Declaration, Definition and Calling](Documentation/Functions/functions.md#function-declaration-definition-and-calling)
- [Types of Functions](Documentation/Functions/functions.md#types-of-functions)
- [Arguments and Return Values](Documentation/Functions/functions.md#four-types-of-user-defined-functions)
- [Parameter Passing](Documentation/Functions/parameters.md)
- [Recursion](Documentation/Functions/recursion.md)
- [Inline Functions](Documentation/Functions/inline_functions.md)
- [Nested Functions (GCC)](Documentation/Functions/nested_functions.md)

</details>

<details>
<summary><b>5. Quick Reference</b></summary>

- [C Programming Cheatsheet](Documentation/cheatsheet.md)

</details>

## Requirements

- A C compiler such as [GCC](https://gcc.gnu.org/)
- A text editor

## C basics

- `.h` files commonly hold declarations and macros.
- `.c` files contain source code.
- `main()` is the entry point in a hosted C program.
- `printf()` writes formatted output. `scanf()` reads formatted input into supplied addresses.

## Example

```c
#include <stdio.h>
#include <math.h>

int main(void) {
    double number = 16;
    double result = sqrt(number);
    printf("Square root of %.2f is %.2f\n", number, result);
    return 0;
}
```

Some toolchains require `-lm` when linking math functions.

Read [Basic Rules & Syntax](Documentation/Basics/syntax.md) next.
