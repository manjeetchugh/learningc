# Read and Write Structures in C

`fwrite()` and `fread()` transfer object representations without text conversion.

| Mode | Use |
| --- | --- |
| `rb` | Read binary |
| `wb` | Create or truncate for binary writing |
| `ab` | Append binary data |

## Syntax

```c
size_t fwrite(const void *ptr, size_t size, size_t nmemb, FILE *stream);
size_t fread(void *ptr, size_t size, size_t nmemb, FILE *stream);
```

`ptr` points to the buffer, `size` is bytes per element and `nmemb` is the element count. Both functions return the number of complete elements transferred.

## Write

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

## Read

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

> [!IMPORTANT]
> Check returned counts before using records. A short read can indicate EOF or an error. Raw structure layout, padding and byte order vary across systems. Define a portable format for interchange.

## Example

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

<!-- nav:start -->

---

**Step 29 of 45** · ⬅️ [Reading files](reading_content_of_file.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: EOF and file deletion](eof_and_file_deletion.md) ➡️

<!-- nav:end -->
