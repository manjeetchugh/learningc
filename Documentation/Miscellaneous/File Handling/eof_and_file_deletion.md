# EOF and File Deletion in C

## Read to end of file

`EOF` is a negative integer constant. `getc()` and `fgetc()` return a character as `int`, or `EOF` on end of file or error. Store the result in an `int`.

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        perror("data.txt");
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

```c
int getc(FILE *stream);
```

```c
#include <stdio.h>

int main(void) {
    FILE *fp = fopen("data.txt", "r");
    if (fp == NULL) {
        perror("data.txt");
        return 1;
    }

    int ch;
    while ((ch = getc(fp)) != EOF) {
        printf("%c", ch);
    }

    int failed = ferror(fp);
    if (failed) {
        perror("getc");
    }
    if (fclose(fp) == EOF) {
        return 1;
    }
    return failed ? 1 : 0;
}
```

## Check stream status

```c
int feof(FILE *stream);
```

`feof()` becomes nonzero after a read attempts to pass the end. Use `ferror()` to detect read errors.

```c
int ch = getc(fp);
if (ch == EOF) {
    if (feof(fp)) {
        printf("End of file\n");
    } else if (ferror(fp)) {
        fprintf(stderr, "Unable to read\n");
    }
} else {
    printf("Read character: %c\n", ch);
}
```

## Delete a file

```c
int remove(const char *filename);
```

`remove()` returns zero on success. Close the stream first for portability and verify the path before deleting.

```c
#include <stdio.h>

int main(void) {
    const char *file = "file.txt";

    if (remove(file) == 0) {
        printf("File deleted successfully.\n");
        return 0;
    }

    printf("Error: Unable to delete the file.\n");
    return 1;
}
```

<!-- nav:start -->

---

**Step 30 of 45** · ⬅️ [Binary records](read_write_structures_file.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Header files](../Header%20Files/header_files.md) ➡️

<!-- nav:end -->
