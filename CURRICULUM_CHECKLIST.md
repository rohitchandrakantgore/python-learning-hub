# Python Developer Curriculum Checklist

Use this checklist to track topics covered by this repository. Mark an item
complete only when it has clear notes and a focused example or exercise.

Status labels:

- [x] Covered
- [~] Partially covered
- [ ] Not yet covered

## 1. Python fundamentals

- [x] Python installation and virtual environments
- [x] Keywords, operators, and control flow
- [x] Variables and assignment
- [x] Object identity and equality
- [x] Mutability and aliasing
- [x] Shallow and deep copying
- [x] Python script execution and bytecode
- [x] Numbers, booleans, strings, lists, tuples, sets, and dictionaries
- [x] Truthiness and membership
- [x] Comprehensions
- [~] Arrays and NumPy basics
- [ ] Advanced numeric operations

## 2. Functions

- [x] Function definitions and return values
- [x] Positional and keyword arguments
- [~] Variable scope
- [x] Recursive functions
- [x] First-class functions
- [x] Lambda functions
- [x] `map`, `filter`, and `reduce`
- [x] Closures
- [x] Function decorators
- [~] Parameter validation and signatures

## 3. Object-oriented Python

- [x] Classes and objects
- [x] Instance and class attributes
- [x] Instance, class, and static methods
- [x] Constructors and destructor concepts
- [x] Encapsulation and properties
- [x] Inheritance and method overriding
- [~] Polymorphism
- [~] Abstract classes
- [ ] Descriptors
- [ ] Metaclasses
- [ ] Weak references
- [ ] Advanced multiple-inheritance behavior

## 4. Exceptions and resource handling

- [x] Built-in exceptions
- [x] `try`, `except`, `else`, and `finally`
- [x] Raising exceptions
- [x] Custom exception classes
- [x] Context managers
- [ ] Exception groups
- [ ] Exception design best practices in large applications

## 5. Modules and packages

- [x] Modules and imports
- [x] Package-relative structure
- [x] `__name__ == "__main__"`
- [~] Circular imports
- [~] Public and private APIs
- [ ] Package build and publication
- [ ] Namespace packages
- [ ] Dependency locking and reproducible environments

## 6. Files and data

- [x] Reading and writing text files
- [x] JSON
- [x] CSV
- [x] `pathlib`
- [x] Temporary files
- [ ] Binary file formats
- [ ] XML and TOML
- [ ] Streaming large files
- [ ] Atomic file writes

## 7. Data structures and algorithms

- [ ] Lists, stacks, queues, and deques
- [ ] Linked lists
- [ ] Trees and graphs
- [ ] Searching and sorting
- [ ] Hash tables
- [ ] Recursion and dynamic programming
- [ ] Heaps and priority queues
- [ ] Time and space complexity

## 8. Intermediate Python

- [x] Iterators
- [x] Generators and generator expressions
- [ ] `yield from`
- [ ] `itertools`
- [ ] `collections`
- [ ] `functools`
- [ ] `enum`
- [ ] Named tuples
- [x] Dataclasses
- [x] Type annotations
- [~] Generics
- [~] Protocols
- [ ] `TypedDict`
- [ ] Runtime versus static type validation

## 9. Standard library

- [x] `random`
- [x] `re`
- [~] `datetime`
- [~] `subprocess`
- [x] `argparse`
- [x] `logging`
- [ ] `threading` internals
- [ ] `multiprocessing` internals
- [ ] `asyncio` advanced patterns
- [ ] `sqlite3`
- [ ] `socket`
- [ ] `email`
- [ ] `tempfile`
- [ ] `shutil`
- [ ] Environment-variable configuration

## 10. Concurrency and parallelism

- [x] Threads
- [x] Processes
- [x] Process and thread pools
- [x] Shared-state locking
- [x] Basic `asyncio`
- [~] Async iterators and context managers
- [~] Task coordination
- [ ] Cancellation and structured concurrency
- [ ] Synchronization primitives
- [ ] CPU-bound, I/O-bound, and parallel workload selection
- [ ] `InterpreterPoolExecutor`
- [ ] Distributed queues and task systems
- [ ] Celery task queues and worker lifecycle
- [ ] RabbitMQ brokers, exchanges, queues, and acknowledgements
- [ ] Reliable task processing: retries, idempotency, and dead-letter handling

## 11. Testing and quality

- [x] `unittest`
- [~] Arrange-act-assert tests
- [ ] Pytest fixtures
- [ ] Parametrized tests
- [ ] Mocking and patching
- [ ] Test coverage
- [ ] Property-based testing
- [ ] Integration tests
- [ ] Performance tests
- [ ] Linters and formatters

## 12. Debugging and performance

- [~] Print and logging-based debugging
- [ ] Breakpoints and debugger workflows
- [ ] Stack trace analysis
- [ ] Profiling
- [ ] Benchmarking
- [ ] Memory profiling
- [ ] Garbage collection
- [ ] GIL behavior

## 13. Packaging and engineering

- [x] Virtual environments
- [x] `requirements.txt`
- [x] `pyproject.toml`
- [x] GitHub Actions
- [ ] `pip` internals
- [ ] Modern build backends
- [ ] Package publishing
- [ ] Pre-commit hooks
- [ ] Documentation generation
- [ ] Semantic versioning
- [ ] Release automation

## 14. Databases

- [ ] Relational database concepts
- [ ] SQL fundamentals
- [ ] SQLite
- [ ] Transactions and isolation
- [ ] Indexes and query planning
- [ ] ORM fundamentals
- [ ] Migrations
- [x] Django ORM examples
- [ ] SQLAlchemy examples

## 15. Web development and APIs

- [x] Flask concept demo
- [x] FastAPI concept demo
- [x] Django concept demo
- [x] Django REST Framework fundamentals
- [~] Authentication
- [~] API validation
- [ ] API versioning
- [ ] Pagination and filtering
- [ ] Rate limiting
- [ ] Caching
- [ ] Background tasks
- [ ] Celery integration with a web application
- [ ] RabbitMQ as a message broker for background jobs
- [ ] OpenAPI design
- [ ] WebSockets

## 16. Data and scientific Python

- [~] NumPy
- [x] Pandas Series and DataFrames
- [x] Pandas indexing and selection
- [x] Pandas practice examples
- [x] Pydantic fundamentals
- [ ] NumPy vectorization
- [ ] Matplotlib charts and visualization
- [ ] Data cleaning workflows
- [ ] Data validation pipelines

## 17. Security and operations

- [~] Secret handling through environment variables
- [ ] Input validation
- [ ] Authentication and authorization
- [ ] Password and token security
- [ ] HTTPS and secure transport
- [ ] Dependency vulnerability review
- [ ] Safe serialization
- [ ] Docker basics
- [ ] Application deployment
- [ ] AWS SDK for Python (`boto3`) fundamentals
- [ ] AWS credentials, IAM permissions, and safe configuration
- [ ] Common AWS service integrations (S3, SQS)
- [ ] Observability and metrics

## 18. Design patterns

- [x] Simple Factory
- [x] Abstract Factory
- [x] Builder
- [x] Prototype
- [x] Singleton
- [ ] Factory Method
- [ ] Structural patterns
- [ ] Behavioral patterns
- [ ] Dependency injection
- [ ] Composition over inheritance

## Highest-priority additions

1. SQLAlchemy and relational database fundamentals
2. Pytest fixtures, mocking, and integration testing
3. Background jobs with Celery and RabbitMQ
4. HTTP requests and API client handling
5. Docker and deployment basics
6. AWS SDK for Python (`boto3`) with S3 and SQS
7. NumPy vectorization and practical data workflows
8. Matplotlib visualization
9. `collections`, `itertools`, and advanced iterator patterns
10. Profiling, benchmarking, packaging, and publishing
