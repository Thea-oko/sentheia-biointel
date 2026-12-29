from src.visualization import plot_dataset
from src.summary import summarize_dataset, flag_sequences
from src.fasta_parser import analyze_fasta
from src.fastq_parser import analyze_fastq
from src.reports import export_csv, export_json


def generate_reports(results, name):
    export_csv(
        results,
        f"data/processed/{name}.csv"
    )

    export_json(
        results,
        f"data/processed/{name}.json"
    )

    summary = summarize_dataset(results)
    flagged = flag_sequences(results)

    summary["flagged_sequences"] = len(flagged)
    summary["flagged_records"] = flagged

    export_json(
        summary,
        f"data/processed/{name}_summary.json"
    )
    plot_dataset(
        results,
        summary,
        f"data/processed/{name}_visualization.png"
    )
    print(f"Total bases: {summary['total_bases']}")
    print(f"Flagged sequences: {len(flagged)}")


def main():
    print("Sentheia BioIntel")
    print("=" * 40)

    print("\nFASTA ANALYSIS")

    fasta_results = analyze_fasta("data/raw/sample.fasta")

    print(f"Sequences analyzed: {len(fasta_results)}")

    generate_reports(fasta_results, "fasta_report")

    print("\nFASTQ ANALYSIS")

    fastq_results = analyze_fastq("data/raw/sample.fastq")

    print(f"Reads analyzed: {len(fastq_results)}")

    generate_reports(fastq_results, "fastq_report")

    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    main()