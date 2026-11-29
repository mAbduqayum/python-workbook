import re

import pytest

NUMBER_PATTERN = re.compile(r"-?\d+(?:\.\d+)?")


@pytest.mark.parametrize(
    "input_value, expected_factors",
    [
        ("72", ["2", "2", "2", "3", "3"]),
        ("17", ["17"]),
        ("12", ["2", "2", "3"]),
        ("100", ["2", "2", "5", "5"]),
        ("2", ["2"]),
    ],
)
def test_prime_factors(solution, input_value, expected_factors):
    result = solution.run(input_text=f"{input_value}\n")

    factor_lines = []
    for line in result.stdout.splitlines():
        numbers = NUMBER_PATTERN.findall(line)
        if numbers:
            factor_lines.append(numbers)

    expected_lines = [[factor] for factor in expected_factors]
    assert factor_lines == expected_lines, (
        f"Expected {expected_factors} (one per line), got {result.stdout!r}"
    )


@pytest.mark.parametrize("input_value", ["1", "0", "-5"])
def test_prime_factors_error(solution, input_value):
    result = solution.run(input_text=f"{input_value}\n")

    assert "error" in result.stdout.lower()
