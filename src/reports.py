import csv
import json
from pathlib import Path


def export_csv(results, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fields = [
        "sample_id",
        "length",
        "A",
        "T",
        "G",
        "C",
        "N",
        "gc_content",
        "ambiguous_percentage"
    ]

    quality_fields = [
        "mean_quality",
        "minimum_quality",
        "maximum_quality",
        "low_quality_bases",
        "low_quality_percentage"
    ]

    has_quality = any(
        "mean_quality" in result for result in results
    )

    if has_quality:
        fields.extend(quality_fields)

    with open(output_path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for result in results:
            counts = result["nucleotide_counts"]

            row = {
                "sample_id": result["sample_id"],
                "length": result["length"],
                "A": counts["A"],
                "T": counts["T"],
                "G": counts["G"],
                "C": counts["C"],
                "N": counts["N"],
                "gc_content": result["gc_content"],
                "ambiguous_percentage": result["ambiguous_percentage"]
            }

            if has_quality:
                for field in quality_fields:
                    row[field] = result.get(field)

            writer.writerow(row)

    print(f"CSV report saved: {output_path}")

def export_json(results, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w") as file:
        json.dump(results, file, indent=4)

    print(f"JSON report saved: {output_path}")
