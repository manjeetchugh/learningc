# C Programming 

Welcome to the **C Programming** section of my learning repository!

This folder contains C programs created while learning and practicing the fundamentals of the C programming language.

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


## 🛠️ Requirements

- A C compiler, such as [GCC](https://gcc.gnu.org/) or [Turbo C++](https://developerinsider.co/download-turbo-c-for-windows-7-8-8-1-and-windows-10-32-64-bit-full-screen/)
- A code editor, such as [Visual Studio Code](https://code.visualstudio.com/download)

## Note
-Header files in C are stored under the extension .h For eg:
```
 never_gonna_give_you_up.h
```
-Source Code  files in C are stored under the extension .c For eg:
```
 never_gonna_let_you_down.c
```
### History of C and yadayada..
- C is a general-purpose, mid-level programming language.
- Developed by Dennis M. Ritchie in 1972 at Bell Laboratories.
- Initially created for developing the UNIX operating system.

<details>
  <summary>OPTIONAL[some more boring facts]</summary>
  
 - Known for its speed, efficiency, and flexibility.
 - Used in operating systems, embedded systems, and compilers.
 - Supports structured programming.
 - Provides pointers and direct memory access.
 - Portable across different platforms.
 - Influenced languages like C++, Java, and C#.
 - Widely used for system programming and application development.

</details>

## Cutting the crap 
<img width="800" height="400" alt="image" src="https://github.com/user-attachments/assets/eeafa92a-b66d-4f81-b1cb-95eaa4942a08" />

Soooo! What's this code

Lemme explain that easily

But first the very _obvious_ output 
```
Hello World
```
#### Head(Header)
<table width="100%">
  <tr>
    <td valign="top" width="60%" rowspan="2" style="padding-right: 20px;">
      <pre><code>#include &lt;stdio.h&gt;</code></pre>
      <p>Think of <code>#include &lt;stdio.h&gt;</code> like  Captain America. It tells the compiler(Nick fury) about all the basic functions required and  the compiler in turn assembles them before the user input code in main() is evaluated.</p>
     <p>Similarly you can assemble(call) more basic functions from the built-in libraries.</p>
     <p> For eg:<pre><code>
#include &lt;stdio.h&gt;
#include &lt;math.h&gt;

int main() 
{
    double number = 16;
    double result = sqrt(number);
    printf("Square root of %.2f is %.2f\n", number, result);
    return 0;
}
</pre></code>
Here we call the math.h library because we needed the sqrt() function</p>
    </td>
    <td align="right" valign="top" width="40%">
      <img width="100%" alt="header" src="https://github.com/user-attachments/assets/ebb59e54-9b99-48c2-9f82-2d38430a7e88" />
    </td>
  </tr>
  <tr>
    <td align="right" valign="top" width="40%">
      <img width="100%" height="auto" alt="b3qvn5" src="https://github.com/user-attachments/assets/f4d85787-c7aa-47a9-8cac-cfed062a6529" />
    </td>
  </tr>
</table>

### Main




<table width="100%">
  <tr>
    <td valign="top" width="60%" rowspan="2" style="padding-right: 20px;">
      <p> <code>main()</code> is the compulsory function that has to be defined in which the code is run
      <pre><code>
#include &lt;stdio.h&gt;
#include &lt;math.h&gt;

int main() {
 Here goes the real code 
 Hint:You start by defining the variables (int x;)
}
      </code></pre>
      </pre>
  </p>
  <tr>
    <td align="right" valign="top" width="40%">
      <img width="100%" height="auto" alt="b3qvn5" src="https://github.com/user-attachments/assets/11d58934-11e4-4c0d-b2ad-d8b66f102048" />
    </td>
  </tr>
</table>

## Some General Functions
- ```printf()```prints the given string or a variable when specified by a format specifier(%d is for int; More about this in the cheatsheet)
  
For eg:```printf("Your age is %d",age);```
- ```scanf()```scans for input value from the user (*Requires the use of pointer &)
  
For eg:```scanf("%d",&age);```

### Now that you have read the basic of C check out [Basic Rules & Syntax](Documentation/Basics/syntax.md)

## 📈 Learning in Progress

This repository will continue to grow as I learn new concepts, solve problems, and improve my programming skills.

Happy Coding! 🍻
---

<br>

<img
  width="70%"
  alt="Footer"
  src="https://github.com/user-attachments/assets/00ef04cb-3e5c-4b6d-be10-ca6885d60f9c"/>

