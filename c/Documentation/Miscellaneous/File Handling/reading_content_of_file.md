# Reading Content of a File in C

Reading a file involves opening it, retrieving its contents, and closing it after use. C provides several functions for text and binary input.

## Steps to Read a File

1. Open the file with `fopen()` and check for failure.
2. Read using an appropriate input function.
3. Close the stream with `fclose()`.

| Function | Reads | Suitable for |
| --- | --- | --- |
| `fgetc()` | Character | Character-by-character processing |
| `fgets()` | Line or part of a line | Text containing spaces |
| `fscanf()` | Formatted input | Structured text records |
| `fread()` | Binary blocks | Arrays and records |

## Reading Text with fgets()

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

The first example uses `fgets()` to read a line or a portion of a line into a character array. It is useful for text containing spaces, including configuration and log files.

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
