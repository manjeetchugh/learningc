# File Handling in C

File handling in C includes creating, opening, reading, writing, and closing files. The standard I/O library provides functions such as `fopen()`, `fwrite()`, `fread()`, `fseek()`, and `fprintf()` for these operations.

## Open a File in C

Use `fopen()` with a filename or path and an access mode. Relative paths are resolved from the program's current working directory.

```c
#include <stdio.h>

int main(void) {
    FILE *fptr = fopen("filename.txt", "r");
    if (fptr == NULL) {
        printf("The file is not opened.\n");
        return 1;
    }

    fclose(fptr);
    return 0;
}
```

**Example output if the file cannot be opened**

```text
The file is not opened.
```

Opening with `"r"` requires an existing file. Other modes can create a file.

> [!WARNING]
> Check the return value of `fopen()` for `NULL` before using the stream.

### Syntax of fopen()

```c
FILE *fopen(const char *filename, const char *mode);
```

- `filename` is the path to the file.
- `mode` specifies the requested access.
- On success, `fopen()` returns a stream pointer. On failure, it returns `NULL`.

## File Opening Modes

| Mode | Description |
| --- | --- |
| `r` | Read an existing text file |
| `rb` | Read an existing binary file |
| `w` | Write a text file, creating or truncating it |
| `wb` | Write a binary file, creating or truncating it |
| `a` | Append to a text file, creating it if needed |
| `ab` | Append to a binary file, creating it if needed |
| `r+` | Read and write an existing text file |
| `rb+` | Read and write an existing binary file |
| `w+` | Read and write, creating or truncating a text file |
| `wb+` | Read and write, creating or truncating a binary file |
| `a+` | Read and append, creating a text file if needed |
| `ab+` | Read and append, creating a binary file if needed |

The `b` flag selects binary mode. It can appear before or after `+`, as in `"a+b"` and `"ab+"`.

> [!CAUTION]
> Modes containing `w` truncate an existing file when it is opened successfully.

## Create a File

Modes such as `w`, `w+`, and `a` can create a file when it does not exist.

```c
#include <stdio.h>

int main(void) {
    FILE *fptr = fopen("file.txt", "w");
    if (fptr == NULL) {
        perror("file.txt");
        return 1;
    }
    if (fclose(fptr) == EOF) {
        perror("fclose");
        return 1;
    }
    printf("The file is created successfully.\n");
    return 0;
}
```

## Write to a File

Use `fprintf()` or `fputs()` to write text to a stream.

| Function | Description |
| --- | --- |
| `fprintf()` | Writes formatted output |
| `fputs()` | Writes a string without adding a newline |
| `fputc()` | Writes one character |
| `fwrite()` | Writes a specified number of elements |

```c
#include <stdio.h>

int main(void) {
    const char data[] = "A Computer Science Tutorial";
    FILE *fptr = fopen("file.txt", "w");
    if (fptr == NULL) {
        perror("file.txt");
        return 1;
    }

    int result = fputs(data, fptr);
    if (result != EOF) {
        result = fputs("\n", fptr);
    }
    int closed = fclose(fptr);
    if (result == EOF || closed == EOF) {
        fprintf(stderr, "Write failed.\n");
        return 1;
    }
    printf("Data successfully written to file.txt\n");
    return 0;
}
```

**Output**

```text
Data successfully written to file.txt
```

## Reading From a File

Use `fscanf()` for formatted input and `fgets()` for lines of text. Other functions include `fgetc()` for individual characters and `fread()` for blocks of data.

```c
#include <stdio.h>

int main(void) {
    FILE *fptr = fopen("file.txt", "r");
    if (fptr == NULL) {
        perror("file.txt");
        return 1;
    }

    char data[50];
    while (fgets(data, sizeof data, fptr) != NULL) {
        printf("%s", data);
    }

    int failed = ferror(fptr);
    if (failed) {
        perror("fgets");
    }
    if (fclose(fptr) == EOF) {
        perror("fclose");
        return 1;
    }
    return failed ? 1 : 0;
}
```

**Example output after running the writing example**

```text
A Computer Science Tutorial
```

The stream position advances as data is read. Character-reading functions such as `fgetc()` return `EOF` on end of file or error.

> [!TIP]
> Check the return value of the read operation and use `ferror()` to distinguish an error from end of file.

### Reading One Character at a Time with fgetc()

`fgetc()` returns the next character as an `int`, or `EOF` on end of file or a read error. It is useful for character-by-character processing, counting, and filtering.

```c
int fgetc(FILE *stream);
```

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("file.txt", "r");
    if (fp == NULL) {
        perror("file.txt");
        return 1;
    }

    int ch;
    while ((ch = fgetc(fp)) != EOF) {
        putchar(ch);
    }

    int failed = ferror(fp);
    if (failed) {
        perror("fgetc");
    }
    if (fclose(fp) == EOF) {
        return 1;
    }
    return failed ? 1 : 0;
}
```

The loop displays each character until `fgetc()` returns `EOF`.

> [!IMPORTANT]
> Store the result of `fgetc()` in an `int` so that every character value can be distinguished from `EOF`.

### Reading Lines with fgets()

The preceding example uses `fgets()` to read a line or a portion of a line into a character array. It is useful for text containing spaces, including configuration and log files.

```c
char *fgets(char *str, int size, FILE *stream);
```

### Reading Formatted Data with fscanf()

Use `fscanf()` to extract values from structured text records.

```c
int fscanf(FILE *stream, const char *format, ...);
```

For example, suppose `file.txt` contains the following records.

```text
Raman 12
Kunal 25
Vikas 6
```

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("file.txt", "r");
    if (fp == NULL) {
        perror("file.txt");
        return 1;
    }

    char name[50];
    int age;
    while (fscanf(fp, "%49s %d", name, &age) == 2) {
        printf("Name: %s  Age: %d\n", name, age);
    }

    int failed = ferror(fp);
    if (failed) {
        perror("fscanf");
    }
    if (fclose(fp) == EOF) {
        return 1;
    }
    return failed ? 1 : 0;
}
```

**Output**

```text
Name: Raman  Age: 12
Name: Kunal  Age: 25
Name: Vikas  Age: 6
```

The loop continues while both values are assigned. A malformed record also stops the loop.

### Reading Binary Blocks with fread()

```c
size_t fread(void *ptr, size_t size, size_t count, FILE *stream);
```

`fread()` reads blocks into memory and returns the number of complete elements read. It can load arrays or records from a binary file.

The following example writes a sample course record and reads it back.

```c
#include <stdio.h>

struct Course {
    int price;
    char cname[100];
};

int main(void) {
    const struct Course sample = {
        .price = 6000,
        .cname = "Data Structures and Algorithms - Self Paced"
    };

    FILE *fp = fopen("file.bin", "wb");
    if (fp == NULL) {
        perror("file.bin");
        return 1;
    }

    size_t written = fwrite(&sample, sizeof sample, 1, fp);
    int closed = fclose(fp);
    if (written != 1 || closed == EOF) {
        fprintf(stderr, "Could not write the course record.\n");
        return 1;
    }

    fp = fopen("file.bin", "rb");
    if (fp == NULL) {
        perror("file.bin");
        return 1;
    }

    struct Course course;
    size_t count = fread(&course, sizeof course, 1, fp);
    closed = fclose(fp);
    if (count != 1 || closed == EOF) {
        fprintf(stderr, "Could not read the course record.\n");
        return 1;
    }

    printf("Course Name = %s Price = %d\n", course.cname, course.price);
    return 0;
}
```

**Output**

```text
Course Name = Data Structures and Algorithms - Self Paced Price = 6000
```

## Closing a File

Use `fclose()` to close a stream and release its associated resources. It also flushes buffered output.

```c
fclose(file_pointer);
```

Check for `EOF` from `fclose()` when a write may have failed.

## Move the File Position

Use `fseek()` to change a stream's position. The offset is measured from the origin specified by `SEEK_SET`, `SEEK_CUR`, or `SEEK_END`.

```c
fseek(fptr, offset, origin);
```

For example, after writing to a binary update stream, seek back to the beginning before reading:

```c
if (fseek(fptr, 0L, SEEK_SET) != 0) {
    perror("fseek");
}
```

`rewind()` returns the position to the beginning and clears the stream's error indicator. Text streams have restrictions on valid offsets.

> [!IMPORTANT]
> When switching between reading and writing on an update stream, follow the required flushing or positioning rules. Check the result of `fseek()`.

## Read and Write in a Binary File

Open a binary stream with a mode such as `"rb"`, `"wb"`, or `"ab"`. The `.bin` extension is optional.

### Write to a Binary File

```c
fwrite(ptr, size, nmemb, file_pointer);
```

- `ptr` points to the block of memory to write.
- `size` is the size of each element in bytes.
- `nmemb` is the number of elements.
- `file_pointer` is the output stream.

The return value is the number of complete elements written.

```c
#include <stdio.h>

struct threeNum {
    int n1, n2, n3;
};

int main(void) {
    struct threeNum num = {1, 5, 6};
    FILE *fptr = fopen("binaryFile.bin", "wb");
    if (fptr == NULL) {
        perror("binaryFile.bin");
        return 1;
    }

    size_t written = fwrite(&num, sizeof num, 1, fptr);
    int closed = fclose(fptr);
    if (written != 1 || closed == EOF) {
        fprintf(stderr, "Write operation failed.\n");
        return 1;
    }
    printf("Write operation successful.\n");
    return 0;
}
```

### Reading from a Binary File

```c
fread(ptr, size, nmemb, file_pointer);
```

The parameters describe the destination buffer, element size, element count, and input stream. The return value is the number of complete elements read.

```c
#include <stdio.h>

struct threeNum {
    int n1, n2, n3;
};

int main(void) {
    struct threeNum num;
    FILE *fptr = fopen("binaryFile.bin", "rb");
    if (fptr == NULL) {
        perror("binaryFile.bin");
        return 1;
    }

    size_t count = fread(&num, sizeof num, 1, fptr);
    int closed = fclose(fptr);
    if (count != 1 || closed == EOF) {
        fprintf(stderr, "Read operation failed.\n");
        return 1;
    }

    printf("n1: %d\tn2: %d\tn3: %d\n", num.n1, num.n2, num.n3);
    return 0;
}
```

**Output after running the binary writing example**

```text
n1: 1    n2: 5    n3: 6
```

> [!NOTE]
> Raw structure representations can differ across systems due to padding, byte order, and type sizes. Use a defined portable format for interchange.

## More Functions for C File Operations

| Function | Description |
| --- | --- |
| `fopen()` | Open or create a file |
| `fclose()` | Close a stream |
| `fgets()` | Read a line or part of a line |
| `fprintf()` | Write formatted output |
| `fscanf()` | Read formatted input |
| `getc()` | Read a character |
| `putc()` | Write a character |
| `fseek()` | Set the stream position |
| `ftell()` | Report the stream position |
| `rewind()` | Return to the beginning |
| `fread()` / `fwrite()` | Read or write blocks of elements |

> [!NOTE]
> `getw()` and `putw()` exist on some systems as extensions. They are outside standard C. Use `fread()` and `fwrite()` with an explicitly defined format for portable binary I/O.
