# Multithreading in C

Threads run concurrently within a process. Each has its own stack, registers and program counter; threads share code, data and open files. Parallel work can improve CPU utilization and responsiveness.

## Pthreads

Include `<pthread.h>` and compile with `-pthread`.

```sh
gcc program.c -o program -pthread
```

### Create and join

`pthread_create(&thread, attr, routine, arg)` starts `routine(arg)`. Use `NULL` for default attributes. The routine takes and returns `void *`.

`pthread_join(thread, &result)` waits for a joinable thread and retrieves its return value. Pass `NULL` to ignore it. Both calls return zero on success or an error number on failure.

```c
#include <pthread.h>
#include <stdio.h>

void *worker(void *arg) {
    (void)arg;
    puts("Thread is running");
    return NULL;
}

int main(void) {
    pthread_t thread;
    int rc = pthread_create(&thread, NULL, worker, NULL);
    if (rc != 0) {
        fprintf(stderr, "pthread_create: %d\n", rc);
        return 1;
    }
    rc = pthread_join(thread, NULL);
    if (rc != 0) {
        fprintf(stderr, "pthread_join: %d\n", rc);
        return 1;
    }
    return 0;
}
```

Returning from the routine is equivalent to calling `pthread_exit(value)`. That call never returns. Returning from `main` ends the process, including its other threads.

### Compare thread IDs

`pthread_self()` returns the calling thread's ID. Compare IDs with `pthread_equal()`; `pthread_t` has an implementation-dependent representation. An ID may be reused after its lifetime ends.

```c
void *worker(void *arg) {
    pthread_t *main_id = arg;
    if (!pthread_equal(pthread_self(), *main_id))
        puts("Worker differs from main thread");
    return NULL;
}
```

Pass `&main_id` from `main` after setting `pthread_t main_id = pthread_self();`. Keep it alive until the worker finishes.

### Cancel a thread

`pthread_cancel(thread)` requests cancellation. The target's cancellation state and type determine when it takes effect. Deferred cancellation, the default, occurs at cancellation points such as `sleep()`. Use cleanup handlers for resources held across cancellation points.

```c
#include <pthread.h>
#include <stdio.h>
#include <unistd.h>

void *worker(void *arg) {
    (void)arg;
    for (;;) {
        puts("Thread is running...");
        sleep(1);
    }
    return NULL;
}

int main(void) {
    pthread_t thread;
    if (pthread_create(&thread, NULL, worker, NULL) != 0) return 1;
    sleep(5);
    if (pthread_cancel(thread) != 0) return 1;
    void *result;
    if (pthread_join(thread, &result) != 0) return 1;
    if (result == PTHREAD_CANCELED) puts("Worker cancelled");
    return 0;
}
```

Output depends on scheduling. Joining retrieves `PTHREAD_CANCELED` when cancellation succeeds.

## Synchronization

- **Mutex:** one holder at a time.
- **Semaphore:** coordinates access with a counter.
- **Condition variable:** waits for a predicate under a mutex. Recheck the predicate in a loop after waking.
- **Barrier:** waits for a group of threads to arrive.
- **Read-write lock:** permits multiple readers or one writer.

## Trade-offs

- **Benefits:** responsiveness, shared resources and potential parallel speedup.
- **Costs:** scheduling overhead, synchronization and greater complexity.
- **Race condition:** outcome depends on timing. Conflicting unsynchronized memory accesses can create a data race and undefined behavior.
- **Deadlock:** threads wait indefinitely on one another.
- **Starvation:** a thread repeatedly fails to obtain resources.

<!-- nav:start -->

---

**Step 42 of 45** · ⬅️ [Generic selection](generic_keyword.md) · 🏠 [All topics](../../README.md) · 🗒️ [Cheatsheet](../cheatsheet.md) · [Next: Signals](signals.md) ➡️

<!-- nav:end -->
