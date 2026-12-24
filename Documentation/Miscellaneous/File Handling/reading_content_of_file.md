# Reading Files in C

Open with `fopen()`, check for `NULL`, read, then close with `fclose()`.

| Function | Reads |
| --- | --- |
| `fgetc()` | One character as `int` |
| `fgets()` | A line or part of a line |
| `fscanf()` | Formatted values |
| `fread()` | Binary elements |

## Characters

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

Store the result in an `int` to distinguish characters from `EOF`. Check `ferror()` after reading.

## Lines

```c
char *fgets(char *str, int size, FILE *stream);
```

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

## Formatted records

```c
int fscanf(FILE *stream, const char *format, ...);
```

```text
Name: Raman  Age: 12
Name: Kunal  Age: 25
Name: Vikas  Age: 6
```

Check the number of assigned fields. Malformed input can stop the loop before EOF.

## Binary blocks

```c
size_t fread(void *ptr, size_t size, size_t count, FILE *stream);
```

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

`fread()` returns the number of complete elements read.

<!-- nav:start -->

---

**Step 28 of 45** · ⬅️ [File handling](file_handling.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Binary records](read_write_structures_file.md) ➡️

<!-- nav:end -->
