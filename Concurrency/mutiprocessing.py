"""Examples of processes for CPU-bound work and isolated state."""

from multiprocessing import Pool, Process, Queue, cpu_count
from multiprocessing.queues import Queue as QueueType
from os import getpid, getppid
from queue import Empty


def greet(name: str) -> None:
    """Run a simple function in a child process."""
    print(f"Hello: {name}")


def square(number: int) -> int:
    """Return a value that can be computed independently in a worker process."""
    return number * number


def send_result(queue: QueueType) -> None:
    """Send a small result to the parent process through a queue."""
    queue.put("Result from child process")


def count_up(number: int) -> None:
    """Print process identifiers and count upward."""
    print(f"count_up: parent PID={getppid()}, process PID={getpid()}")
    for value in range(number):
        print(value)


def count_down(number: int) -> None:
    """Print process identifiers and count downward."""
    print(f"count_down: parent PID={getppid()}, process PID={getpid()}")
    for value in range(number, -1, -1):
        print(value)


def demonstrate_queue() -> None:
    """Pass data between processes instead of relying on shared variables."""
    queue = Queue()
    process = Process(target=send_result, args=(queue,))
    process.start()

    # Drain the queue before joining; a child can block if its queue pipe is full.
    try:
        result = queue.get(timeout=5)
    except Empty:
        # Surface a missing message instead of waiting forever on queue.get().
        process.join()
        raise
    else:
        process.join()
    finally:
        # Release the queue's pipe and its background feeder thread.
        queue.close()
        queue.join_thread()

    print(result)
    if process.exitcode != 0:
        raise RuntimeError(f"Queue worker exited with code {process.exitcode}")


def main() -> None:
    print(f"Available CPUs: {cpu_count()}")
    print(f"Main process: parent PID={getppid()}, process PID={getpid()}")

    greeting_process = Process(target=greet, args=("Rohit",))
    greeting_process.start()
    greeting_process.join()
    if greeting_process.exitcode != 0:
        raise RuntimeError(
            f"Greeting process exited with code {greeting_process.exitcode}"
        )

    # Pool workers receive serialized inputs and return independent results.
    with Pool(processes=min(4, cpu_count())) as pool:
        print(f"Squares: {pool.map(square, [1, 2, 3, 4, 5])}")

    demonstrate_queue()

    processes = [
        Process(target=count_up, args=(5,)),
        Process(target=count_down, args=(5,)),
    ]
    for process in processes:
        process.start()
    for process in processes:
        process.join()
        if process.exitcode != 0:
            raise RuntimeError(f"Worker process exited with code {process.exitcode}")


# With the spawn start method, this guard prevents child processes from rerunning
# the parent program when they import this module.
if __name__ == "__main__":
    main()
