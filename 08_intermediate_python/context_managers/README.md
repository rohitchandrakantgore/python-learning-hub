# Context Managers

Context managers allocate and release resources through `with`. They are useful
for files, locks, transactions, temporary state, and cleanup that must happen
even if an operation raises an exception.

Topics:

- `with` and `as`
- `__enter__` and `__exit__`
- `contextlib.contextmanager`
- Exception suppression
- Resource cleanup
