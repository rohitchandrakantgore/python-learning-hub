# Python Learning Hub

A personal, topic-oriented repository for learning Python from fundamentals
through web frameworks, data libraries, concurrency, and object-oriented design.

## Learning path

| Stage | Area | What it covers |
| --- | --- | --- |
| 1 | [01_fundamentals](01_fundamentals/) | Keywords, operators, control flow, script execution, data types, truthiness |
| 2 | [02_functions](02_functions/) | Functions, arguments, scopes, recursion, lambdas, and generators |
| 3 | [03_object_oriented_python](03_object_oriented_python/) | Classes, inheritance, encapsulation, polymorphism, and OOP best practices |
| 4 | [04_exceptions](04_exceptions/) | Exception hierarchy, custom exceptions, and resilient error handling |
| 5 | [05_modules_and_packages](05_modules_and_packages/) | Imports, modules, packages, and relative package structure |
| 6 | [06_files_and_data](06_files_and_data/) | Text, JSON, CSV, paths, and file handling |
| 7 | [07_data_structures_and_algorithms](07_data_structures_and_algorithms/) | Data structures, algorithms, complexity, and problem-solving patterns |
| 8 | [08_intermediate_python](08_intermediate_python/) | Decorators, context managers, dataclasses, and typing |
| 9 | [09_standard_library](09_standard_library/) | Standard-library modules and practical examples |
| 10 | [10_concurrency](10_concurrency/) | Threads, processes, async I/O, and synchronization |
| 11 | [11_testing_and_quality](11_testing_and_quality/) | Unit testing, fixtures, mocking, coverage, and quality tools |
| 12 | [12_debugging_and_performance](12_debugging_and_performance/) | Logging, debugging, profiling, benchmarking, and memory |
| 13 | [13_packaging_and_engineering](13_packaging_and_engineering/) | CLI tools, dependencies, packaging, automation, and releases |
| 14 | [14_databases](14_databases/) | SQL, SQLite, transactions, ORMs, and migrations |
| 15 | [15_web_development_and_apis](15_web_development_and_apis/) | Django, Flask, FastAPI, REST APIs, and background jobs with Celery and RabbitMQ |
| 16 | [16_data_libraries](16_data_libraries/) | Pandas, NumPy, Matplotlib, Pydantic, and data workflows |
| 17 | [17_security_and_operations](17_security_and_operations/) | Security, configuration, deployment, Docker, observability, and AWS integrations with Boto3 |
| 18 | [18_design_patterns](18_design_patterns/) | Creational and later structural and behavioral patterns |

For a detailed topic-by-topic status, see [CURRICULUM_CHECKLIST.md](CURRICULUM_CHECKLIST.md).

The Django and Flask applications in Stage 15 are runnable concept demos. They
should remain in this repository until they have a separate deployment, release
lifecycle, or independent project repository.

## Setup

Python 3.14 is the recorded development runtime. Create an isolated
environment and install the repository dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running examples

### Concurrency

```bash
python 10_concurrency/multithreading.py
python 10_concurrency/multiprocessing_examples.py
```

### Flask

```bash
cd 15_web_development_and_apis/flask
python main.py
python -m unittest -v
```

The API is available at `http://127.0.0.1:5000/api/products`.

### Django

```bash
cd 15_web_development_and_apis/django/demo_project
python manage.py check
python manage.py migrate
python manage.py test
python manage.py runserver
```

The development server is available at `http://127.0.0.1:8000/`.

### FastAPI

```bash
cd 15_web_development_and_apis/fastapi
python -m uvicorn main:app --reload
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

### Jupyter notebooks

```bash
python -m jupyter notebook
```

Open an `.ipynb` file from the repository to work through its exercises.

## Testing

Run the available test suites from the repository root:

```bash
python -m compileall -q .
cd 15_web_development_and_apis/flask
python -m unittest -v
cd ../django/demo_project
python manage.py check
python manage.py test
```

## Learning conventions

- Keep concept explanations and runnable examples easy to distinguish.
- Prefer a small, focused example for one concept.
- Add tests for framework behavior and utility functions where practical.
- Use migrations for Django model changes.
- Do not commit virtual environments, notebook checkpoints, databases, secrets,
  or generated build outputs.
- Keep notebook outputs small or clear them before committing large output
  diffs.
