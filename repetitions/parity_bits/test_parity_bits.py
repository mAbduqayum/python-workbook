import re

import pytest

INTEGER_PATTERN = re.compile(r"-?\d+")


def non_empty_lines(output: str) -> list[str]:
    return [line.strip() for line in output.splitlines() if line.strip()]


@pytest.mark.parametrize(
    "input_values, expected_parity",
    [
        ("00000000\n\n", "0"),
        ("11111111\n\n", "0"),
        ("10101010\n\n", "0"),
        ("10101011\n\n", "1"),
        ("00000001\n\n", "1"),
        ("11110000\n\n", "0"),
    ],
)
def test_parity_bits(solution, input_values, expected_parity):
    result = solution.run(input_text=input_values)

    lines = non_empty_lines(result.stdout)
    assert len(lines) == 1, f"Expected 1 output line, got {result.stdout!r}"

    numbers = INTEGER_PATTERN.findall(lines[0])
    assert numbers == [expected_parity], (
        f"Expected parity {expected_parity!r}, got {lines[0]!r}"
    )


@pytest.mark.parametrize(
    "invalid_input",
    [
        "1010\n\n",
        "101010101\n\n",
        "10102010\n\n",
        "abcdefgh\n\n",
    ],
)
def test_parity_bits_error(solution, invalid_input):
    result = solution.run(input_text=invalid_input)

    lines = non_empty_lines(result.stdout)
    assert len(lines) == 1, f"Expected 1 output line, got {result.stdout!r}"
    assert "error" in lines[0].lower()


def test_parity_bits_multiple_inputs(solution):
    cases = [
        ("00000000", "0"),
        ("10101011", "1"),
        ("1010", "error"),
        ("10102010", "error"),
        ("00000001", "1"),
        ("11111111", "0"),
        ("101010101", "error"),
        ("10101010", "0"),
    ]
    input_values = "\n".join(value for value, _ in cases) + "\n\n"

    result = solution.run(input_text=input_values)
    lines = non_empty_lines(result.stdout)

    assert len(lines) == len(cases), (
        f"Expected {len(cases)} output lines, got {len(lines)}: {result.stdout!r}"
    )

    for line, (_, expected) in zip(lines, cases, strict=True):
        if expected == "error":
            assert "error" in line.lower(), f"Expected error line, got {line!r}"
        else:
            numbers = INTEGER_PATTERN.findall(line)
            assert numbers == [expected], f"Expected parity {expected!r}, got {line!r}"


def test_parity_bits_immediate_sentinel(solution):
    result = solution.run(input_text="\n")

    assert result.stdout == ""
