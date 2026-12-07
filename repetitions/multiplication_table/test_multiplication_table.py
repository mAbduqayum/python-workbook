def test_multiplication_table(solution):
    result = solution.run(input_text="")

    lines = [line for line in result.stdout.splitlines() if line.strip()]
    assert len(lines) == 9, f"Expected 9 rows, got {len(lines)}: {result.stdout!r}"

    for row, line in enumerate(lines, start=1):
        expected_row = [str(row * col) for col in range(1, 10)]
        actual_row = line.split()
        assert actual_row == expected_row, (
            f"Row {row}: expected {expected_row}, got {actual_row}"
        )
