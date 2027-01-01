note = input().upper()
output = "invalid note"

if len(note) == 2:
    note_name, octave_char = note
    if note_name in "CDEFGAB" and (octave_char in "01234567" or note == "C8"):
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
        output = f"{frequency:.2f}"

print(output)
