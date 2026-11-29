import math
import re

import pytest

NUMBER_PATTERN = re.compile(r"-?\d+(?:\.\d+)?")


@pytest.mark.parametrize(
    "input_value, expected_sqrt",
    [
        ("2", math.sqrt(2)),
        ("16", 4.0),
        ("25", 5.0),
        ("100", 10.0),
        ("144", 12.0),
        ("4215", math.sqrt(4215)),
        ("12345", math.sqrt(12345)),
    ],
)
def test_square_root(solution, input_value, expected_sqrt):
    result = solution.run(input_text=f"{input_value}\n")

    numbers = NUMBER_PATTERN.findall(result.stdout)
    assert numbers, f"Expected numeric output, got: {result.stdout!r}"

    actual = float(numbers[-1])
    assert abs(actual - expected_sqrt) < 1e-6
