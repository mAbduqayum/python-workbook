def classify_feedback(output: str) -> list[str]:
    feedback = []
    for line in output.splitlines():
        lower = line.lower()
        matches = []
        if "too low" in lower:
            matches.append("low")
        if "too high" in lower:
            matches.append("high")
        if "correct" in lower:
            matches.append("correct")
        if len(matches) == 1:
            feedback.append(matches[0])
    return feedback


def test_guess_number_reads_guesses(solution):
    # A script that prints "correct!" without reading guesses must fail.
    result = solution._execute(input_text="")
    assert result.returncode != 0 or "correct" not in result.stdout.lower()


def test_guess_number_hints_and_random_target(solution):
    # Guess every integer in 1..100 in varied orders so every run lands on the
    # hidden target and every preceding hint can be verified against it.
    probe_sequences = [
        [1, 100, *range(2, 100)],
        [100, 1, *range(99, 1, -1)],
        [50, 25, 75, *(n for n in range(1, 101) if n not in {50, 25, 75})],
        [1, 100, *range(2, 100)],
        [100, 1, *range(99, 1, -1)],
        [50, 25, 75, *(n for n in range(1, 101) if n not in {50, 25, 75})],
    ]

    seen_targets = set()
    seen_feedback = set()

    for guesses in probe_sequences:
        input_text = "".join(f"{n}\n" for n in guesses)
        result = solution.run(input_text=input_text)
        feedback = classify_feedback(result.stdout)

        assert feedback, f"Expected feedback lines, got {result.stdout!r}"
        assert feedback[-1] == "correct", (
            f"Expected game to end with 'correct!', got {feedback!r}"
        )
        assert feedback.count("correct") == 1, (
            f"Expected exactly one 'correct!' line, got {feedback!r}"
        )
        assert len(feedback) <= len(guesses), (
            f"More feedback lines ({len(feedback)}) than guesses ({len(guesses)})"
        )

        target = guesses[len(feedback) - 1]
        seen_targets.add(target)
        seen_feedback.update(feedback)

        for guess, reply in zip(
            guesses[: len(feedback) - 1], feedback[:-1], strict=True
        ):
            expected = "low" if guess < target else "high"
            assert reply == expected, (
                f"Target {target}, guess {guess}: expected {expected!r}, got {reply!r}"
            )

    assert "low" in seen_feedback, "Expected 'too low' feedback on low guesses"
    assert "high" in seen_feedback, "Expected 'too high' feedback on high guesses"
    assert len(seen_targets) >= 2, (
        f"Target appears hardcoded rather than random: always {seen_targets}"
    )
