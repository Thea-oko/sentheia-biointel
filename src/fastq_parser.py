from src.sequences import analyze_sequence
from src.quality import analyze_quality


def read_fastq(file_path):
    records = []

    with open(file_path, "r") as file:
        while True:
            header = file.readline()

            if not header:
                break

            header = header.rstrip("\r\n")
            sequence = file.readline().rstrip("\r\n")
            separator = file.readline().rstrip("\r\n")
            quality = file.readline().rstrip("\r\n")

            if not header.startswith("@") or not header[1:].strip():
                raise ValueError("Invalid FASTQ header")

            if not separator.startswith("+"):
                raise ValueError("Invalid FASTQ separator")

            if not sequence or any(base.isspace() for base in sequence):
                raise ValueError("Invalid FASTQ sequence")

            if len(sequence) != len(quality):
                raise ValueError(
                    "Sequence and quality lengths do not match"
                )

            records.append({
                "sample_id": header[1:],
                "sequence": sequence.upper(),
                "quality": quality
            })

    return records


def analyze_fastq(file_path):
    records = read_fastq(file_path)
    results = []

    for record in records:
        result = analyze_sequence(record["sequence"])
        quality_result = analyze_quality(record["quality"])

        result["sample_id"] = record["sample_id"]
        result.update(quality_result)

        results.append(result)

    return results


if __name__ == "__main__":
    results = analyze_fastq("data/raw/sample.fastq")

    for result in results:
        print("\n" + "=" * 40)

        for key, value in result.items():
            print(f"{key}: {value}")