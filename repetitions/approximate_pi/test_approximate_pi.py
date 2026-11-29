import re

NUMBER_PATTERN = re.compile(r"-?\d+(?:\.\d+)?")


def test_approximate_pi(solution):
    result = solution.run(input_text="")

    approximations = []
    for line in result.stdout.splitlines():
        numbers = NUMBER_PATTERN.findall(line)
        if numbers:
            approximations.append(float(numbers[-1]))

    assert len(approximations) >= 15, (
        f"Expected at least 15 approximation lines, got {len(approximations)}"
    )

    first_approximation = approximations[0]
    assert abs(first_approximation - 3.0) < 1e-6, (
        f"Expected first approximation to be 3.0, got {first_approximation}"
    )

    last_approximation = approximations[-1]
    assert 3.13 < last_approximation < 3.16, (
        f"Expected 15th approximation near pi, got {last_approximation}"
    )
