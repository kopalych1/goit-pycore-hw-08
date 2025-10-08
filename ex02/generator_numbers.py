from typing import Callable, Generator
from re import compile


def generator_numbers(text: str) -> Generator[float, None, None]:
    """Extract all floating-point numbers from a given text.

    Args:
        text (str): Input string containing numbers.

    Yields:
        float: Floating-point numbers found in the text.

    Raises:
        TypeError: If the provided argument is not a string.
    """

    if not isinstance(text, str):
        raise TypeError("Argument must be a string")

    pattern = compile(r"\b\d+(?:\.\d+)?\b")
    for match in pattern.finditer(text):
        yield float(match.group())


def sum_profit(
    text: str, func: Callable[[str], Generator[float | int, None, None]]
) -> float | int:
    """Calculate the total sum of all floating-point numbers found in a text.

    Args:
        text (str): Input string containing numeric values.
        func (Callable[[str], Generator[float, None, None]]):
            Function that extracts numbers from text (e.g., generator_numbers).

    Returns:
        float: Sum of all numbers found in the text.

    Raises:
        TypeError: If arguments have invalid types.
    """

    if not isinstance(text, str):
        raise TypeError("Argument 1 must be a string")
    if not isinstance(func, Callable):
        raise TypeError("Argument 2 must be a Callable")

    return sum(func(text))


if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями "
        "27.45 і 324.00 доларів.    55    25.11  0001.5111125"
    )

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")
