def shift_word(seq, shift):
    return seq[shift:] + seq[:shift]


A = [1, 1, -1]
print(shift_word(A, 1))