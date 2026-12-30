"""Demonstrate domain-specific exceptions and focused exception handling."""

from dataclasses import dataclass


class InsufficientBalanceError(Exception):
    """Raised when an account cannot complete a withdrawal."""


@dataclass
class Account:
    """Store a balance and enforce withdrawal rules."""

    balance: float

    def withdraw(self, amount: float) -> float:
        """Withdraw a positive amount or raise a descriptive exception."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise InsufficientBalanceError(
                f"Cannot withdraw {amount}; balance is {self.balance}"
            )
        self.balance -= amount
        return self.balance


def main() -> None:
    account = Account(balance=100)

    try:
        account.withdraw(150)
    except ValueError as error:
        print(error)
    except InsufficientBalanceError as error:
        print(error)


if __name__ == "__main__":
    main()
