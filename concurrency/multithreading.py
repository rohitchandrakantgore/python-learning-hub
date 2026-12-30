"""Examples of threads for overlapping I/O-bound work and sharing state."""

import time
from concurrent.futures import ThreadPoolExecutor
from threading import Lock, Thread


def greet(name: str) -> None:
    """Run a simple function in a separate thread."""
    print(f"Hello: {name}")


def simulate_download(file_number: int) -> str:
    """Simulate waiting for an I/O operation such as a download."""
    # This wait stands in for network or disk I/O; it is not CPU-heavy work.
    time.sleep(1)
    return f"File {file_number} downloaded"


def demonstrate_thread_pool() -> None:
    """Use a bounded pool to run independent I/O-bound tasks."""
    with ThreadPoolExecutor(max_workers=5) as pool:
        # map returns results in input order, even if tasks finish out of order.
        for result in pool.map(simulate_download, range(5)):
            print(result)


def demonstrate_lock() -> None:
    """Protect a shared counter from concurrent updates."""
    count = 0
    lock = Lock()

    def increment() -> None:
        nonlocal count
        for _ in range(1_000):
            # Keep the whole update protected because count is shared by threads.
            with lock:
                count += 1

    threads = [Thread(target=increment) for _ in range(10)]
    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    # All worker threads have finished, so the final count is safe to read.
    print(f"Counter: {count}")


def main() -> None:
    greeting_thread = Thread(target=greet, args=("Rohit",))
    greeting_thread.start()
    greeting_thread.join()

    demonstrate_thread_pool()
    demonstrate_lock()


if __name__ == "__main__":
    main()
