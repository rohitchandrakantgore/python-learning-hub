import unittest

from math_utils import add, divide


class MathUtilsTests(unittest.TestCase):
    """Verify normal results and the division-by-zero contract."""

    def test_add(self) -> None:
        self.assertEqual(add(10, 20), 30)

    def test_divide(self) -> None:
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
