def clean_sequence(sequence):
    """
    Convert sequence to uppercase
    and remove whitespace.
    """

    sequence = sequence.upper()

    sequence = "".join(sequence.split())

    return sequence


def validate_sequence(sequence):
    """
    Check whether a DNA sequence
    contains only A, T, G and C.
    """

    sequence = clean_sequence(sequence)

    if not sequence:
        return False, "Sequence is empty."

    valid_bases = set("ATGC")

    invalid_bases = set(sequence) - valid_bases

    if invalid_bases:
        return False, f"Invalid characters: {invalid_bases}"

    return True, "Valid DNA sequence."