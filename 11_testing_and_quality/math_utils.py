"""Small pure functions used by the unit-testing example."""

def add(left: int, right: int) -> int:
    """Return the sum of two integers."""
    return left + right


def divide(left: float, right: float) -> float:
    """Divide left by right and reject division by zero."""
    if right == 0:
        raise ZeroDivisionError("right cannot be zero")
    return left / right
