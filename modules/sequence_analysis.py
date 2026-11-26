from collections import Counter


def calculate_gc_content(sequence):

    sequence = sequence.upper()

    total = len(sequence)

    if total == 0:
        return 0

    gc_count = sequence.count("G") + sequence.count("C")

    gc_percentage = (gc_count / total) * 100

    return round(gc_percentage, 2)


def calculate_at_content(sequence):

    sequence = sequence.upper()

    total = len(sequence)

    if total == 0:
        return 0

    at_count = sequence.count("A") + sequence.count("T")

    at_percentage = (at_count / total) * 100

    return round(at_percentage, 2)


def nucleotide_frequency(sequence):

    sequence = sequence.upper()

    frequency = Counter(sequence)

    return {
        "A": frequency.get("A", 0),
        "T": frequency.get("T", 0),
        "G": frequency.get("G", 0),
        "C": frequency.get("C", 0)
    }


def sequence_length(sequence):

    return len(sequence)