"""Demonstrate temporary JSON and CSV file handling with pathlib."""

import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def main() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)

        json_path = root / "person.json"
        json_path.write_text(
            json.dumps({"name": "Rohit", "role": "Python learner"}),
            encoding="utf-8",
        )
        print(json.loads(json_path.read_text(encoding="utf-8")))

        csv_path = root / "people.csv"
        with csv_path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=["name", "role"])
            writer.writeheader()
            writer.writerow({"name": "Rohit", "role": "Python learner"})

        with csv_path.open("r", newline="", encoding="utf-8") as csv_file:
            print(list(csv.DictReader(csv_file)))


if __name__ == "__main__":
    main()
