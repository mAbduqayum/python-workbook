import pytest


@pytest.mark.parametrize(
    "note, expected_output",
    [
        ("C4", "261.63"),
        ("D4", "293.66"),
        ("E4", "329.63"),
        ("F4", "349.23"),
        ("G4", "392.00"),
        ("A4", "440.00"),
        ("B4", "493.88"),
        ("X4", "invalid note"),
        ("Z4", "invalid note"),
        ("c4", "261.63"),  # lowercase input
        ("a4", "440.00"),  # lowercase input
        # Octaves other than 4
        ("C3", "130.81"),
        ("A5", "880.00"),
        ("C5", "523.26"),
        ("A3", "220.00"),
        ("C0", "16.35"),
        ("c0", "16.35"),
        ("B7", "3951.04"),
        ("C8", "4186.08"),
        ("c8", "4186.08"),
        ("D8", "invalid note"),
        ("B8", "invalid note"),
        ("C9", "invalid note"),
        ("C", "invalid note"),
        ("C10", "invalid note"),
    ],
)
def test_note_frequency(solution, note, expected_output):
    solution.check_output(input_text=f"{note}\n", expected_output=expected_output)
