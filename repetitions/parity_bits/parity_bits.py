bit_string = input()

while bit_string != "":
    is_eight_bits = len(bit_string) == 8
    ones_count = 0

    if is_eight_bits:
        for bit in bit_string:
            if bit == "1":
                ones_count += 1
            elif bit != "0":
                is_eight_bits = False
                break

    if not is_eight_bits:
        print("Error: Input must be exactly 8 bits")
    else:
        # Even parity: the parity bit must make the total number of 1s even
        if ones_count % 2 == 0:
            parity_bit = 0
        else:
            parity_bit = 1

        print(f"Parity bit: {parity_bit}")

    bit_string = input()
