# Exceptions

Exceptions report that normal execution cannot continue safely. Handle
exceptions only when the caller can recover, add useful context, or should stop
with a clear error.

Use `try`/`except` for the expected failure, `else` for successful code, and
`finally` for cleanup. Do not catch `Exception` when a specific exception would
describe the situation better.

Topics:

- Built-in exception hierarchy
- `try`, `except`, `else`, and `finally`
- `raise` and exception chaining
- Custom exception types
- Context managers for cleanup
- Validation versus programming errors
