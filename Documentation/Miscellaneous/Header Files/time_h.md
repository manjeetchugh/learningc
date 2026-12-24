# time.h in C

`<time.h>` provides calendar time, conversions, formatting and CPU time.

| Type | Meaning |
| --- | --- |
| `time_t` | Calendar time, encoded by the implementation |
| `clock_t` | Processor time in clock ticks |
| `struct tm` | Date and time components |

## struct tm

| Member | Range or meaning |
| --- | --- |
| `tm_sec` | 0–60, including leap seconds |
| `tm_min`, `tm_hour` | 0–59, 0–23 |
| `tm_mday` | 1–31 |
| `tm_mon` | 0–11 |
| `tm_year` | Years since 1900 |
| `tm_wday` | 0–6, Sunday first |
| `tm_yday` | 0–365 |
| `tm_isdst` | Daylight saving indicator |

## Local time

```c
#include <stdio.h>
#include <time.h>

int main(void) {
    time_t now = time(NULL);
    if (now == (time_t)-1) {
        return 1;
    }

    struct tm *local = localtime(&now);
    if (local == NULL) {
        return 1;
    }

    printf("%s", asctime(local));
    return 0;
}
```

## UTC

`gmtime()` converts calendar time to UTC components.

```c
#include <stdio.h>
#include <time.h>

int main(void) {
    time_t now = time(NULL);
    if (now == (time_t)-1) {
        return 1;
    }

    struct tm *utc = gmtime(&now);
    if (utc == NULL) {
        return 1;
    }

    printf("%s", asctime(utc));
    return 0;
}
```

## Time differences and CPU time

`difftime()` returns the difference in seconds. Calendar clocks can be adjusted. For CPU seconds, divide the difference between `clock()` readings by `CLOCKS_PER_SEC`.

```c
#include <stdio.h>
#include <time.h>

int main(void) {
    time_t start = time(NULL);
    int a, b;
    if (start == (time_t)-1 || scanf("%d %d", &a, &b) != 2) {
        return 1;
    }

    printf("Sum of %d and %d is %d\n", a, b, a + b);

    time_t end = time(NULL);
    if (end == (time_t)-1) {
        return 1;
    }

    printf("Elapsed time: %.2f seconds\n", difftime(end, start));
    return 0;
}
```

## Format time

```c
#include <stdio.h>
#include <time.h>

int main(void) {
    time_t now = time(NULL);
    if (now == (time_t)-1) {
        return 1;
    }

    struct tm *local = localtime(&now);
    char buffer[80];
    if (local == NULL ||
        strftime(buffer, sizeof buffer, "Time is %I:%M %p.", local) == 0) {
        return 1;
    }

    puts(buffer);
    return 0;
}
```

| Function | Purpose |
| --- | --- |
| `time()` | Get calendar time |
| `localtime()`, `gmtime()` | Convert to local or UTC components |
| `mktime()` | Convert local components to calendar time |
| `asctime()`, `ctime()` | Format as text |
| `strftime()` | Format into a buffer |

<!-- nav:start -->

---

**Step 32 of 45** · ⬅️ [Header files](header_files.md) · 🏠 [All topics](../../../README.md) · 🗒️ [Cheatsheet](../../cheatsheet.md) · [Next: Preprocessor](../Preprocessor/c_preprocessors.md) ➡️

<!-- nav:end -->
