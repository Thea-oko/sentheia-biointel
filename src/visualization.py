from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def plot_dataset(results, summary, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    names = [result["sample_id"] for result in results]

    positions = list(range(len(results)))

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    fig.suptitle(
        "Sentheia BioIntel | Dataset Analysis",
        fontsize=18,
        fontweight="bold"
    )

    # Nucleotide composition
    counts = summary["nucleotide_counts"]

    axes[0, 0].bar(
        list(counts.keys()),
        list(counts.values()),
        color=["#2A9D8F", "#457B9D", "#E9C46A",
               "#E76F51", "#94A3B8"]
    )

    axes[0, 0].set_title("Nucleotide Composition")
    axes[0, 0].set_ylabel("Base Count")

    # GC content
    gc_values = [
        result["gc_content"]
        if result["gc_content"] is not None
        else float("nan")
        for result in results
    ]

    axes[0, 1].bar(
        positions,
        gc_values,
        color="#2A9D8F"
    )

    for i, result in enumerate(results):
        if result["gc_content"] is None:
            axes[0, 1].text(i, 3, "N/A", ha="center")

    axes[0, 1].set_title("GC Content")
    axes[0, 1].set_ylabel("GC Content (%)")
    axes[0, 1].set_ylim(0, 100)
    axes[0, 1].set_xlim(-0.5, len(results) - 0.5)

    # Sequence length
    lengths = [result["length"] for result in results]

    axes[1, 0].bar(
        positions,
        lengths,
        color="#457B9D"
    )

    axes[1, 0].set_title("Sequence Length")
    axes[1, 0].set_ylabel("Length (bp)")

    # FASTQ quality or FASTA ambiguous bases
    if all("mean_quality" in result for result in results):
        values = [
            result["mean_quality"] for result in results
        ]

        colors = [
            "#2A9D8F" if value >= 30 else "#E76F51"
            for value in values
        ]

        axes[1, 1].bar(
            positions,
            values,
            color=colors
        )

        axes[1, 1].axhline(
            30,
            color="gray",
            linestyle="--",
            label="Q30 reference"
        )

        axes[1, 1].set_title("Mean Read Quality")
        axes[1, 1].set_ylabel("Phred Score")
        axes[1, 1].legend()

    else:
        values = [
            result["ambiguous_percentage"]
            for result in results
        ]

        axes[1, 1].bar(
            positions,
            values,
            color="#E76F51"
        )

        axes[1, 1].set_title("Ambiguous Bases")
        axes[1, 1].set_ylabel("Percentage (%)")
        axes[1, 1].set_ylim(0, 100)

    for ax in [axes[0, 1], axes[1, 0], axes[1, 1]]:
        ax.set_xticks(positions)
        ax.set_xticklabels(names, rotation=30, ha="right")

    for ax in axes.flat:
        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)

    fig.tight_layout(rect=[0, 0, 1, 0.95])

    fig.savefig(output_path, dpi=200)
    plt.close(fig)

    print(f"Visualization saved: {output_path}")