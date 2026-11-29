import re

import pytest

INTEGER_PATTERN = re.compile(r"-?\d+")


def extract_integers(output: str) -> list[str]:
    return INTEGER_PATTERN.findall(output)


@pytest.mark.parametrize(
    "input_value, expected_sequence",
    [
        ("1\n0\n", ["1"]),
        ("3\n0\n", ["3", "10", "5", "16", "8", "4", "2", "1"]),
        ("5\n0\n", ["5", "16", "8", "4", "2", "1"]),
        ("10\n0\n", ["10", "5", "16", "8", "4", "2", "1"]),
    ],
)
def test_collatz(solution, input_value, expected_sequence):
    result = solution.run(input_text=input_value)

    numbers = extract_integers(result.stdout)
    assert numbers == expected_sequence, f"Expected {expected_sequence}, got {numbers}"


@pytest.mark.parametrize(
    "input_value, sequences",
    [
        (
            "3\n6\n0\n",
            [
                ["3", "10", "5", "16", "8", "4", "2", "1"],
                ["6", "3", "10", "5", "16", "8", "4", "2", "1"],
            ],
        ),
        (
            "3\n5\n-2\n",
            [
                ["3", "10", "5", "16", "8", "4", "2", "1"],
                ["5", "16", "8", "4", "2", "1"],
            ],
        ),
    ],
)
def test_collatz_multiple_inputs(solution, input_value, sequences):
    result = solution.run(input_text=input_value)

    expected_sequence = [num for seq in sequences for num in seq]
    numbers = extract_integers(result.stdout)
    assert numbers == expected_sequence, f"Expected {expected_sequence}, got {numbers}"


@pytest.mark.parametrize("sentinel", ["0\n", "-1\n", "-5\n"])
def test_collatz_immediate_sentinel(solution, sentinel):
    result = solution.run(input_text=sentinel)

    assert extract_integers(result.stdout) == []
