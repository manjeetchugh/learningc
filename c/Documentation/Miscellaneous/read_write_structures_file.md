# Read/Write Structures From/to a File in C

`fwrite()` and `fread()` write and read blocks of binary data. They can store and retrieve structures without converting their fields to text.

> [!NOTE]
> Raw structures preserve the implementation's object representation, including possible padding. Layout, type sizes, and byte order can vary across systems. Use a defined portable format for data interchange.

## Binary File Modes

| Mode | Purpose |
| --- | --- |
| `rb` | Open an existing file for binary reading |
| `wb` | Open for binary writing, creating or truncating the file |
| `ab` | Append binary data, creating the file if needed |

## Example

The following program writes a student record and reads it back.

```c
#include <stdio.h>

struct Student {
    int id;
    char name[20];
    float marks;
};

int main(void) {
    struct Student s1 = {101, "Rahul", 89.5f};
    struct Student s2;
    FILE *fp = fopen("student.dat", "wb");
    if (fp == NULL) {
        perror("student.dat");
        return 1;
    }

    size_t written = fwrite(&s1, sizeof s1, 1, fp);
    int closed = fclose(fp);
    if (written != 1 || closed == EOF) {
        fprintf(stderr, "Write failed.\n");
        return 1;
    }

    fp = fopen("student.dat", "rb");
    if (fp == NULL) {
        perror("student.dat");
        return 1;
    }

    size_t count = fread(&s2, sizeof s2, 1, fp);
    closed = fclose(fp);
    if (count != 1 || closed == EOF) {
        fprintf(stderr, "Read failed.\n");
        return 1;
    }

    printf("ID: %d\nName: %s\nMarks: %.1f\n", s2.id, s2.name, s2.marks);
    return 0;
}
```

**Output**

```text
ID: 101
Name: Rahul
Marks: 89.5
```

## Syntax and Parameters

```c
size_t fwrite(const void *ptr, size_t size, size_t nmemb, FILE *stream);
size_t fread(void *ptr, size_t size, size_t nmemb, FILE *stream);
```

- `ptr` points to the source or destination memory.
- `size` is the size of each element in bytes, often `sizeof(struct person)`.
- `nmemb` is the number of elements.
- `stream` is the open file stream.

Both functions return the number of complete elements written or read.

## Writing Structures with fwrite()

Open the file in `"wb"` or `"ab"` mode and write the structure's bytes to the stream.

```c
#include <stdio.h>

struct person {
    int id;
    char fname[20];
    char lname[20];
};

int main(void) {
    struct person input = {1, "Rohan", "Sharma"};
    FILE *out = fopen("person.bin", "wb");
    if (out == NULL) {
        perror("person.bin");
        return 1;
    }

    size_t count = fwrite(&input, sizeof input, 1, out);
    int closed = fclose(out);
    if (count != 1 || closed == EOF) {
        fprintf(stderr, "Error writing to file.\n");
        return 1;
    }

    printf("Contents of the structure written successfully\n");
    return 0;
}
```

**Output**

```text
Contents of the structure written successfully
```

## Reading Structures with fread()

Open the file in `"rb"` mode to read records. The following example writes multiple records using `"wb+"`, then rewinds the stream before reading them.

```c
#include <stdio.h>

struct person {
    int id;
    char fname[20];
    char lname[20];
};

int main(void) {
    struct person people[] = {
        {1, "Rohan", "Sharma"},
        {2, "Amit", "Verma"},
        {3, "Neha", "Singh"}
    };
    size_t count = sizeof people / sizeof people[0];
    FILE *file = fopen("person1.dat", "wb+");
    if (file == NULL) {
        perror("person1.dat");
        return 1;
    }

    if (fwrite(people, sizeof people[0], count, file) != count) {
        fprintf(stderr, "Write failed.\n");
        fclose(file);
        return 1;
    }

    if (fseek(file, 0L, SEEK_SET) != 0) {
        perror("fseek");
        fclose(file);
        return 1;
    }

    struct person record;
    printf("Reading records:\n");
    while (fread(&record, sizeof record, 1, file) == 1) {
        printf("ID: %d, Name: %s %s\n", record.id, record.fname, record.lname);
    }

    int failed = ferror(file);
    if (fclose(file) == EOF || failed) {
        fprintf(stderr, "File operation failed.\n");
        return 1;
    }
    return 0;
}
```

**Output**

```text
Reading records:
ID: 1, Name: Rohan Sharma
ID: 2, Name: Amit Verma
ID: 3, Name: Neha Singh
```

> [!IMPORTANT]
> Check the element counts returned by `fread()` and `fwrite()` before using the data. A short read can indicate end of file or an error.
