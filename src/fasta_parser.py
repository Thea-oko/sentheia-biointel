from src.sequences import analyze_sequence

def read_fasta(file_path):
    records = {}
    header = None

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                header = line[1:].strip()

                if not header or header in records:
                    raise ValueError("Invalid or duplicate FASTA header")

                records[header] = ""

            else:
                if header is None:
                    raise ValueError("Missing FASTA header")

                records[header] += line.upper()

    return records


def analyze_fasta(file_path):
    records = read_fasta(file_path)
    results = []

    for header, sequence in records.items():
        result = analyze_sequence(sequence)
        result["sample_id"] = header
        results.append(result)

    return results


if __name__ == "__main__":
    results = analyze_fasta("data/raw/sample.fasta")

    for result in results:
        print("\n" + "=" * 40)

        for key, value in result.items():
            print(f"{key}: {value}")
