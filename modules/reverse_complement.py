def reverse_complement(sequence):

    sequence = sequence.upper()

    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G"
    }

    complementary_sequence = ""

    for nucleotide in sequence:

        complementary_sequence += complement[nucleotide]

    reverse_sequence = complementary_sequence[::-1]

    return reverse_sequence