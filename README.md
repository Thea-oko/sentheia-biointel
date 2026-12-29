# Sentheia BioIntel

An exploratory bioinformatics application for DNA
sequence analysis, genomic data processing and
sequencing quality control.

## Current Features

- DNA sequence validation
- Nucleotide composition and GC content analysis
- Complement and reverse complement generation
- FASTA and FASTQ file processing
- Phred quality score analysis
- Dataset-level summary statistics
- Configurable quality screening thresholds
- CSV and JSON report generation
- Automated data visualizations

## Example Output

### FASTA Analysis

![FASTA analysis](data/processed/fasta_report_visualization.png)

### FASTQ Analysis

![FASTQ analysis](data/processed/fastq_report_visualization.png)

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Technologies

- Python
- Matplotlib
- Git and GitHub
- JSON and CSV
- FASTA and FASTQ

## Current Limitations

- Currently evaluated using synthetic test sequences.
- DNA alphabet restricted to A, T, G, C and N.
- GC content excludes unknown nucleotides.
- FASTQ processing assumes Phred+33 encoding.
- Quality thresholds are experimental screening rules.
- Large-scale performance and biological accuracy
  have not yet been independently benchmarked.

## Roadmap

- Automated unit and integration testing
- Command-line interface
- Public genomic datasets
- Memory-efficient sequence processing
- Benchmarking against established bioinformatics tools
- Interactive dashboard

## Author

Thelma (Thea) Okocha

University of Calgary — BSc Natural Sciences
(Biology and Chemistry)

An independent learning project developed with
AI-assisted programming.

## License

MIT
