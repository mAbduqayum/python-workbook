import re

import pytest

MONEY_PATTERN = re.compile(r"\d+\.\d{2}")


@pytest.mark.parametrize(
    "input_values, expected_total, expected_cash",
    [
        ("10.25\n5.78\n3.12\n\n", "19.15", "19.15"),
        ("4.99\n2.48\n1.22\n\n", "8.69", "8.70"),
        ("7.53\n3.21\n\n", "10.74", "10.75"),
        ("1.01\n\n", "1.01", "1.00"),
        ("1.02\n\n", "1.02", "1.00"),
        ("1.03\n\n", "1.03", "1.05"),
    ],
)
def test_no_pennies(solution, input_values, expected_total, expected_cash):
    result = solution.run(input_text=input_values)

    lines = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    assert len(lines) == 2, f"Expected 2 output lines, got {result.stdout!r}"

    cash_lines = [line for line in lines if "cash" in line.lower()]
    total_lines = [
        line for line in lines if "total" in line.lower() and line not in cash_lines
    ]

    assert len(total_lines) == 1, f"Expected one total line, got {lines!r}"
    assert len(cash_lines) == 1, f"Expected one cash payment line, got {lines!r}"

    assert MONEY_PATTERN.findall(total_lines[0]) == [expected_total], (
        f"Expected total {expected_total!r}, got {total_lines[0]!r}"
    )
    assert MONEY_PATTERN.findall(cash_lines[0]) == [expected_cash], (
        f"Expected cash payment {expected_cash!r}, got {cash_lines[0]!r}"
    )
