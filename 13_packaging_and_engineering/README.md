# Command-Line Applications

Use `argparse` for repeatable command-line tools with predictable arguments,
help text, validation, and exit behavior.

Example:

```bash
python 13_packaging_and_engineering/command_line_example.py Rohit --times 3
```

The positional `name` argument is required. `--times` is optional and limits
the number of greetings to a value from 1 through 5.

Topics:

- Positional arguments
- Optional arguments
- Defaults and choices
- Subcommands
- Help and error output
- Exit codes
