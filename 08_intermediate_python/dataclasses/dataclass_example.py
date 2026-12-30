"""Demonstrate a state-focused class implemented with dataclass."""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Student:
    """Store a student's name and scores."""

    name: str
    scores: list[int] = field(default_factory=list)

    @property
    def average(self) -> float:
        """Return the average score, or zero when no scores exist."""
        return sum(self.scores) / len(self.scores) if self.scores else 0.0


def main() -> None:
    student = Student("Rohit", [85, 92, 88])
    print(student)
    print(f"Average: {student.average:.2f}")


if __name__ == "__main__":
    main()
