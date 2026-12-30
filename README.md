# Python Learning Hub

A personal, topic-oriented repository for learning Python from fundamentals
through web frameworks, data libraries, concurrency, and object-oriented design.

## Repository map

| Area | Topics |
| --- | --- |
| [foundation](foundation/) | Keywords, operators, control flow, and data types |
| [functions](functions/) | Functions, lambda expressions, and functional helpers |
| [oop](oop/) | Classes and object-oriented Python |
| [coding](coding/) | Coding questions and notebook solutions |
| [concurrency](concurrency/) | Async I/O, threads, and process concepts |
| [design_patterns](design_patterns/) | Creational design-pattern notes |
| [standard_library](standard_library/) | Standard-library modules such as random and regular expressions |
| [libraries_and_frameworks](libraries_and_frameworks/) | Library and framework concept notes |

The Django and Flask applications in `libraries_and_frameworks/` are runnable
concept demos. They should remain in this repository until they have a separate
deployment, release lifecycle, or independent project repository.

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
python concurrency/multithreading.py
python concurrency/multiprocessing_examples.py
```

### Flask

```bash
cd libraries_and_frameworks/flask
python main.py
python -m unittest -v
```

The API is available at `http://127.0.0.1:5000/api/products`.

### Django

```bash
cd libraries_and_frameworks/django/demo_project
python manage.py check
python manage.py migrate
python manage.py test
python manage.py runserver
```

The development server is available at `http://127.0.0.1:8000/`.

### FastAPI

```bash
cd libraries_and_frameworks/fastapi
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
cd libraries_and_frameworks/flask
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
