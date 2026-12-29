import pytest


@pytest.mark.parametrize(
    "decibel_level, expected_output",
    [
        (0, "quieter than quiet room"),
        (20, "quieter than quiet room"),
        (25, "quieter than quiet room"),
        (30, "quiet room"),
        (50, "between quiet room and alarm clock"),
        (55, "between quiet room and alarm clock"),
        (70, "alarm clock"),
        (80, "between alarm clock and crying baby"),
        (90, "between alarm clock and crying baby"),
        (100, "crying baby"),
        (115, "between crying baby and jet engine"),
        (120, "between crying baby and jet engine"),
        (140, "jet engine"),
        (145, "louder than jet engine"),
        (150, "louder than jet engine"),
        (200, "louder than jet engine"),
    ],
)
def test_sound_levels(solution, decibel_level, expected_output):
    solution.check_output(
        input_text=f"{decibel_level}\n", expected_output=expected_output
    )
