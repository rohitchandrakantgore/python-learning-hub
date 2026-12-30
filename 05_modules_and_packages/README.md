# Modules and Packages

A module is a `.py` file. A package is a directory containing modules and an
optional `__init__.py`. Imports let Python reuse code without duplicating it.

Topics:

- Import forms
- Module search and `sys.path`
- Package-relative imports
- `__name__ == "__main__"`
- Public and private module APIs
- Circular imports
- Entry points and package structure

## Import guidance

- Import a module with `import package.module`.
- Import a symbol with `from package.module import function_name`.
- Use package-relative imports such as `from .module import name` inside a
  package.
- Keep package entry points in `__init__.py` or a separate `main.py`, rather
  than using `__init__.py` for application behavior.

## Runnable example

The `package_example/` directory contains a small local package. Run it from
the repository root:

```bash
python 05_modules_and_packages/package_example/main.py
```
