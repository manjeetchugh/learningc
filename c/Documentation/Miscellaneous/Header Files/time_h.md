# time.h Header File in C with Examples

The `<time.h>` header provides functions, types, and macros for calendar time, local and UTC conversions, formatting, and processor-time measurements.

## Time Types

- `clock_t` represents processor time measured by `clock()`.
- `time_t` represents calendar time. Its encoding is implementation-defined.
- `struct tm` holds the components of a broken-down date and time.

The standard members of `struct tm` include the following.

| Member | Meaning |
| --- | --- |
| `tm_sec` | Seconds, typically 0 to 59, possibly 60 for a leap second |
| `tm_min` | Minutes, 0 to 59 |
| `tm_hour` | Hours, 0 to 23 |
| `tm_mday` | Day of month, 1 to 31 |
| `tm_mon` | Month, 0 to 11 |
| `tm_year` | Years since 1900 |
| `tm_wday` | Day of week, 0 to 6, with Sunday as 0 |
| `tm_yday` | Day of year, 0 to 365 |
| `tm_isdst` | Daylight saving time indicator |

## Get the Current Local Date and Time

`time()` obtains the current calendar time. `localtime()` converts it to local time components, and `asctime()` formats those components as a string.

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

**Example output**

```text
Tue Apr 15 07:22:42 2025
```

## Print Time in UTC

`gmtime()` converts calendar time to Coordinated Universal Time (UTC) components.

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

**Example output**

```text
Tue Apr 15 12:44:17 2025
```

## Find Time Difference

Use `difftime()` to obtain the difference in seconds between two `time_t` values.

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

> [!NOTE]
> This interval includes time spent waiting for input. Calendar time can also change if the system clock is adjusted.

## Time Using the CPU Clock

`clock()` measures processor time used by the program. Divide the difference in clock ticks by `CLOCKS_PER_SEC` to obtain seconds.

```c
#include <stdio.h>
#include <time.h>

int frequency_of_primes(int n) {
    int count = 0;
    for (int i = 2; i < n; ++i) {
        int prime = 1;
        for (int j = 2; j <= i / j; ++j) {
            if (i % j == 0) {
                prime = 0;
                break;
            }
        }
        count += prime;
    }
    return count;
}

int main(void) {
    clock_t start = clock();
    int count = frequency_of_primes(10000);
    clock_t end = clock();
    if (start == (clock_t)-1 || end == (clock_t)-1) {
        return 1;
    }

    printf("The number of primes below 10000 is: %d\n", count);
    printf("CPU time: %f seconds\n",
           (double)(end - start) / CLOCKS_PER_SEC);
    return 0;
}
```

**Example output**

```text
The number of primes below 10000 is: 1229
CPU time: 0.002837 seconds
```

## Print Time in Hour and Minute Format

`strftime()` formats time components into a character buffer. `%I` specifies the 12-hour clock, `%M` the minutes, and `%p` the locale's AM/PM designation.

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

**Example output**

```text
Time is 09:00 AM.
```

## Functions in the Time Library

| Function | Purpose |
| --- | --- |
| `asctime()` | Format a broken-down time as a string |
| `clock()` | Return processor time in clock ticks |
| `ctime()` | Format calendar time as local time |
| `difftime()` | Return the difference between calendar times in seconds |
| `gmtime()` | Convert calendar time to UTC components |
| `localtime()` | Convert calendar time to local components |
| `mktime()` | Convert local time components to calendar time |
| `time()` | Obtain the current calendar time |
| `strftime()` | Format time components using format specifiers |
