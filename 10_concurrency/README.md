# Concurrency in Python

Concurrency lets multiple tasks make progress during the same period; parallelism
executes tasks at the same instant. The right approach depends on whether work
waits on I/O, uses the CPU, or runs across machines.

## Common approaches

- **Threads** — `threading` and `ThreadPoolExecutor` suit I/O-bound work such
  as network requests and file or database access. Threads share memory and
  are relatively lightweight, but shared state needs synchronization. On
  standard GIL-enabled CPython, threads generally do not speed up pure-Python
  CPU-bound work.
- **Processes** — `multiprocessing` and `ProcessPoolExecutor` suit
  CPU-bound work that can use multiple cores. Processes isolate memory, but
  have more startup and memory overhead, and passing data between them costs
  serialization and communication.
- **Async I/O** — `asyncio` suits many concurrent I/O operations when the
  libraries in use support `async`/`await`. It can manage many waiting tasks
  with one event loop, but a blocking call stalls that loop and CPU-bound work
  is not made parallel.
- **Distributed tasks and queues** — Celery runs tasks on worker processes or
  machines; RabbitMQ is a message broker that routes messages to queues for
  workers to consume. These help distribute work and support operational
  features such as retries, but require additional services and deployment.
- **External programs** — `subprocess` runs command-line tools or other
  programs. It reuses existing tools, but adds process startup and input/output
  coordination costs.

`concurrent.futures` is a high-level interface, not a separate execution
model: use `ThreadPoolExecutor` for threads or `ProcessPoolExecutor` for
processes. For most code, start with synchronous execution and add concurrency
when the workload benefits from it. Python 3.14+ also provides
`InterpreterPoolExecutor` for isolated parallel tasks, with extra data-transfer
and compatibility considerations.

## Examples in this folder

Run the examples from the repository root:

```bash
python3 10_concurrency/multithreading.py
python3 10_concurrency/multiprocessing_examples.py
```

- [`multithreading.py`](multithreading.py) demonstrates starting and joining a
  thread, using a bounded thread pool for simulated I/O, and protecting a
  shared counter with a lock.
- [`multiprocessing_examples.py`](multiprocessing_examples.py) demonstrates starting and joining
  processes, distributing calculations through a process pool, and passing
  data between processes with a queue.

Both scripts use an `if __name__ == "__main__":` guard. This is important for
multiprocessing start methods such as `spawn`; process worker functions should
also be defined at module scope.
