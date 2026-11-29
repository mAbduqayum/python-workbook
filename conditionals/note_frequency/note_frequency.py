note = input()

if len(note) == 2:
    note_name, octave_char = note
    note_name = note_name.upper()
    in_octave_range = octave_char in "01234567" or (
        octave_char == "8" and note_name == "C"
    )

    if note_name in "CDEFGAB" and in_octave_range:
        if note_name == "C":
            base_freq = 261.63
        elif note_name == "D":
            base_freq = 293.66
        elif note_name == "E":
            base_freq = 329.63
        elif note_name == "F":
            base_freq = 349.23
        elif note_name == "G":
            base_freq = 392.00
        elif note_name == "A":
            base_freq = 440.00
        else:
            base_freq = 493.88

        octave = int(octave_char)
        # Each octave up doubles the frequency; the base frequencies are octave 4
        frequency = base_freq * 2 ** (octave - 4)
        print(f"{frequency:.2f}")
    else:
        print("invalid note")
else:
    print("invalid note")
