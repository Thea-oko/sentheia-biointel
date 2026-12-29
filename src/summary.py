def summarize_dataset(results):
    if not results:
        raise ValueError("Dataset is empty")

    total_sequences = len(results)

    total_bases = sum(
        result["length"] for result in results
    )

    counts = {
        "A": 0,
        "T": 0,
        "G": 0,
        "C": 0,
        "N": 0
    }

    for result in results:
        for base in counts:
            counts[base] += result["nucleotide_counts"][base]

    known_bases = total_bases - counts["N"]

    gc_content = (
        (counts["G"] + counts["C"]) / known_bases * 100
        if known_bases > 0 else None
    )

    summary = {
        "total_sequences": total_sequences,
        "total_bases": total_bases,
        "average_length": round(
            total_bases / total_sequences, 2
        ),
        "minimum_length": min(
            result["length"] for result in results
        ),
        "maximum_length": max(
            result["length"] for result in results
        ),
        "nucleotide_counts": counts,
        "gc_content": gc_content,
        "ambiguous_percentage": round(
            counts["N"] / total_bases * 100, 2
        )
    }

    if all("mean_quality" in result for result in results):
        low_quality_bases = sum(
            result["low_quality_bases"]
            for result in results
        )

        summary["low_quality_bases"] = low_quality_bases

        summary["low_quality_percentage"] = round(
            low_quality_bases / total_bases * 100, 2
        )

        summary["q30_percentage"] = round(
            (total_bases - low_quality_bases)
            / total_bases * 100, 2
        )

    return summary


def flag_sequences(
    results,
    max_ambiguous=10,
    max_low_quality=20
):
    flagged_records = []

    for result in results:
        flags = []

        if result["ambiguous_percentage"] > max_ambiguous:
            flags.append("High ambiguous base percentage")

        if result["gc_content"] is None:
            flags.append("No identified nucleotides")

        if result.get("low_quality_percentage", 0) > max_low_quality:
            flags.append("High low-quality base percentage")

        if flags:
            flagged_records.append({
                "sample_id": result["sample_id"],
                "flags": flags
            })

    return flagged_records