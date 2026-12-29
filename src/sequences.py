def validate_sequence(sequence):
    sequence = sequence.upper().strip()
    valid_bases = "ATGCN"

    if len(sequence) == 0:
        return False

    for base in sequence:
        if base not in valid_bases:
            return False

    return True

def count_bases(sequence):
    sequence = sequence.upper().strip()

    if not validate_sequence(sequence):
        raise ValueError("Invalid DNA sequence")

    counts = {
        "A": 0,
        "T": 0,
        "G": 0,
        "C": 0,
        "N": 0
    }

    for base in sequence:
        counts[base] += 1

    return counts

def calculate_gc(sequence):
    counts = count_bases(sequence)

    gc_count = counts["G"] + counts["C"]

    total = counts["A"] + counts["T"] + counts["G"] + counts["C"]

    if total == 0:
        return None

    return (gc_count / total) * 100


def calculate_ambiguous(sequence):
    counts = count_bases(sequence)

    ambiguous = counts["N"]

    total = sum(counts.values())

    return (ambiguous / total) * 100

def complement(sequence):
    sequence = sequence.upper().strip()

    if not validate_sequence(sequence):
        raise ValueError("Invalid DNA sequence")

    pairs = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
        "N": "N"
    }

    return "".join(pairs[base] for base in sequence)

def reverse_complement(sequence):
    return complement(sequence)[::-1]

def analyze_sequence(sequence):
    sequence = sequence.upper().strip()

    if not validate_sequence(sequence):
        raise ValueError("Invalid DNA sequence")

    return {
        "sequence": sequence,
        "length": len(sequence),
        "nucleotide_counts": count_bases(sequence),
        "gc_content": calculate_gc(sequence),
        "ambiguous_percentage": calculate_ambiguous(sequence),
        "complement": complement(sequence),
        "reverse_complement": reverse_complement(sequence)
    }


if __name__ == "__main__":
    result = analyze_sequence("ATGCGTAACN")

    for key, value in result.items():
        print(f"{key}: {value}")


