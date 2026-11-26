from .reverse_complement import reverse_complement


# Standard genetic code

CODON_TABLE = {
    "TTT": "F", "TTC": "F",
    "TTA": "L", "TTG": "L",
    "TCT": "S", "TCC": "S",
    "TCA": "S", "TCG": "S",
    "TAT": "Y", "TAC": "Y",
    "TAA": "*", "TAG": "*",
    "TGT": "C", "TGC": "C",
    "TGA": "*", "TGG": "W",

    "CTT": "L", "CTC": "L",
    "CTA": "L", "CTG": "L",
    "CCT": "P", "CCC": "P",
    "CCA": "P", "CCG": "P",
    "CAT": "H", "CAC": "H",
    "CAA": "Q", "CAG": "Q",
    "CGT": "R", "CGC": "R",
    "CGA": "R", "CGG": "R",

    "ATT": "I", "ATC": "I",
    "ATA": "I", "ATG": "M",
    "ACT": "T", "ACC": "T",
    "ACA": "T", "ACG": "T",
    "AAT": "N", "AAC": "N",
    "AAA": "K", "AAG": "K",
    "AGT": "S", "AGC": "S",
    "AGA": "R", "AGG": "R",

    "GTT": "V", "GTC": "V",
    "GTA": "V", "GTG": "V",
    "GCT": "A", "GCC": "A",
    "GCA": "A", "GCG": "A",
    "GAT": "D", "GAC": "D",
    "GAA": "E", "GAG": "E",
    "GGT": "G", "GGC": "G",
    "GGA": "G", "GGG": "G"
}


def translate_sequence(sequence):

    protein = ""

    for i in range(0, len(sequence) - 2, 3):

        codon = sequence[i:i+3]

        amino_acid = CODON_TABLE.get(codon, "X")

        if amino_acid == "*":
            break

        protein += amino_acid

    return protein


def find_orfs_in_strand(sequence, strand):

    orfs = []

    stop_codons = {"TAA", "TAG", "TGA"}

    sequence_length = len(sequence)

    for frame in range(3):

        for start in range(frame, sequence_length - 2, 3):

            codon = sequence[start:start+3]

            if codon != "ATG":
                continue

            for end in range(start + 3, sequence_length - 2, 3):

                stop = sequence[end:end+3]

                if stop in stop_codons:

                    orf_sequence = sequence[start:end+3]

                    protein = translate_sequence(orf_sequence)

                    # Coordinates are 1-based and inclusive.

                    if strand == "+":
                        original_start = start + 1
                        original_end = end + 3

                    else:
                        original_start = sequence_length - (end + 3) + 1
                        original_end = sequence_length - start

                    orfs.append({
                        "strand": strand,
                        "frame": frame + 1 if strand == "+" else -(frame + 1),
                        "start": original_start,
                        "end": original_end,
                        "length": len(orf_sequence),
                        "sequence": orf_sequence,
                        "protein": protein
                    })

                    break

    return orfs


def find_all_orfs(sequence):

    sequence = sequence.upper()

    reverse_sequence = reverse_complement(sequence)

    forward_orfs = find_orfs_in_strand(sequence, "+")

    reverse_orfs = find_orfs_in_strand(reverse_sequence, "-")

    all_orfs = forward_orfs + reverse_orfs

    all_orfs.sort(key=lambda x: (x["start"], x["end"]))

    return all_orfs
