# File Handling in C

Use `<stdio.h>` streams for text and binary I/O.

## Open

```c
FILE *fopen(const char *filename, const char *mode);
```

`fopen()` returns `NULL` on failure. Relative paths use the working directory.

| Mode | Access |
| --- | --- |
| `r`, `rb` | Read existing file |
| `w`, `wb` | Create or truncate for writing |
| `a`, `ab` | Append, creating if needed |
| `r+`, `rb+` | Read and write existing file |
| `w+`, `wb+` | Read and write, creating or truncating |
| `a+`, `ab+` | Read and append, creating if needed |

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

## Write and read

| Function | Use |
| --- | --- |
| `fprintf()`, `fscanf()` | Formatted text |
| `fputs()`, `fgets()` | Strings and lines |
| `fputc()`, `fgetc()` | Characters |
| `fwrite()`, `fread()` | Blocks of elements |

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

## Position and close

```c
fseek(fptr, offset, origin);
```

Origins are `SEEK_SET`, `SEEK_CUR` and `SEEK_END`. Check `fseek()` for failure. Text streams restrict valid offsets. Follow flushing and positioning rules when switching direction on update streams.

```c
if (fseek(fptr, 0L, SEEK_SET) != 0) {
    perror("fseek");
}
```

```c
fclose(file_pointer);
```

`fclose()` flushes buffered output; check for `EOF` on failure.

## Binary blocks

```c
fwrite(ptr, size, nmemb, file_pointer);
```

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

```c
fread(ptr, size, nmemb, file_pointer);
```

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

Both block functions return the number of complete elements. Raw structures may differ in padding, byte order and type sizes across systems.

<!-- nav:start -->

---

**Step 27 of 45** · ⬅️ [Dynamic allocation](../Memory%20Management/dynamic_memory_allocation.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Reading files](reading_content_of_file.md) ➡️

<!-- nav:end -->
