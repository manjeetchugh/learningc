# Multithreading in C

Multithreading allows multiple threads within a process to execute concurrently. Threads share resources and can improve responsiveness or CPU utilization when work can be divided effectively.

## Threads

Each thread has its own execution state, including a program counter, registers, and stack. Threads in a process share code, data, and open files. Creating threads often costs less than creating separate processes, though the costs depend on the system.

## Implementing Multithreading with Pthreads

The POSIX Threads API provides functions for creating, joining, and synchronizing threads. Include `<pthread.h>` and compile with the compiler's thread option, commonly `-pthread`.

```sh
gcc program.c -o program -pthread
```

### Creating a Thread

```c
int pthread_create(pthread_t *thread, const pthread_attr_t *attr,
                   void *(*routine)(void *), void *arg);
```

- `thread` receives the new thread identifier.
- `attr` specifies attributes; `NULL` selects defaults.
- `routine` is the function the thread executes.
- `arg` is passed to that function.

```c
#include <pthread.h>
#include <stdio.h>

void *foo(void *arg) {
    (void)arg;
    puts("Thread is running");
    return NULL;
}

int main(void) {
    pthread_t thread;
    int result = pthread_create(&thread, NULL, foo, NULL);
    if (result != 0) {
        fprintf(stderr, "pthread_create failed: %d\n", result);
        return 1;
    }
    result = pthread_join(thread, NULL);
    if (result != 0) {
        fprintf(stderr, "pthread_join failed: %d\n", result);
        return 1;
    }
    return 0;
}
```

**Output**

```text
Thread is running
```

### Waiting for a Thread

`pthread_join()` blocks the calling thread until the specified joinable thread terminates. The preceding example joins the new thread before returning from `main()`.

```c
int pthread_join(pthread_t thread, void **retval);
```

The optional `retval` receives the thread's return value. Without joining or otherwise managing the thread's lifetime, the process may exit before the new thread finishes.

### Explicitly Terminating a Thread

A thread can return from its start routine or call `pthread_exit()` explicitly.

```c
void pthread_exit(void *value);
```

```c
#include <pthread.h>
#include <stdio.h>

void *foo(void *arg) {
    (void)arg;
    puts("Thread is running.");
    pthread_exit(NULL);
    /* This statement is never reached. */
}

int main(void) {
    pthread_t thread;
    if (pthread_create(&thread, NULL, foo, NULL) != 0) {
        return 1;
    }
    return pthread_join(thread, NULL) != 0;
}
```

### Cancelling a Thread

`pthread_cancel()` requests cancellation of a thread. When the request takes effect depends on the target's cancellation state and type. Deferred cancellation generally occurs at a cancellation point.

```c
#include <pthread.h>
#include <stdio.h>
#include <unistd.h>

void *worker(void *arg) {
    (void)arg;
    while (1) {
        puts("Thread is running...");
        sleep(1);
    }
    return NULL;
}

int main(void) {
    pthread_t thread;
    if (pthread_create(&thread, NULL, worker, NULL) != 0) {
        return 1;
    }

    sleep(5);
    int result = pthread_cancel(thread);
    if (result != 0) {
        fprintf(stderr, "pthread_cancel failed: %d\n", result);
        return 1;
    }
    if (pthread_join(thread, NULL) != 0) {
        return 1;
    }

    puts("Main thread finished.");
    return 0;
}
```

**Example output**

```text
Thread is running...
Thread is running...
Thread is running...
Thread is running...
Thread is running...
Main thread finished.
```

The number of lines may vary with scheduling.

### Getting the Current Thread ID

`pthread_self()` returns the identifier of the calling thread. Use `pthread_equal()` to compare thread identifiers portably.

```c
#include <pthread.h>
#include <stdio.h>

void *worker(void *arg) {
    pthread_t *expected = arg;
    if (!pthread_equal(pthread_self(), *expected)) {
        puts("Worker differs from main thread");
    }
    return NULL;
}

int main(void) {
    pthread_t self = pthread_self();
    pthread_t thread;
    if (pthread_create(&thread, NULL, worker, &self) != 0) {
        return 1;
    }
    return pthread_join(thread, NULL) != 0;
}
```

This example compares the worker's ID with the main thread's ID. They are distinct while both threads are active. The representation of `pthread_t` is implementation-dependent.

## Common Multithreading Issues

- **Race conditions** — Results depend on timing, such as when threads update a shared counter without synchronization. Conflicting unsynchronized accesses can cause a data race and undefined behavior.
- **Deadlocks** — Threads wait indefinitely for resources held by each other.
- **Starvation** — A thread repeatedly fails to obtain resources needed to make progress.

## Thread Synchronization

Synchronization coordinates access to shared resources.

- **Mutexes** allow one thread at a time to hold a lock.
- **Semaphores** coordinate access using counters.
- **Condition variables** allow threads to wait for a condition while coordinating with a mutex.
- **Barriers** synchronize threads at a point in execution.
- **Read-write locks** allow multiple readers or one writer.

## Advantages

- Can improve CPU utilization and performance.
- Can keep applications responsive while background work runs.
- Enables sharing of process resources.
- Can improve scalability for concurrent tasks.

## Disadvantages

- Increases design and implementation complexity.
- Requires careful synchronization of shared data.
- Introduces risks such as races, deadlocks, and starvation.
- Adds thread creation, scheduling, and management overhead.
