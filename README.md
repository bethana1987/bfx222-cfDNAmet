# bfx222-cfDNAmet — Snakemake cfDNA methylation (WGBS) proof-of-concept

Proof-of-concept Snakemake workflow for bisulfite sequencing methylation processing, designed to mirror a regulated, production-minded pipeline:

**QC → trimming → alignment (Bismark) → deduplication → methylation extraction → CpG filtering**

This repository contains **code only** (no FASTQ, BAM, genome, or result files).

---

## Why methylation for liquid biopsy?
Cancer-specific DNA methylation patterns are stable and highly informative in circulating cell-free DNA (cfDNA).  
They enable early cancer detection and classification by capturing tissue- and tumor-specific epigenetic signatures that remain detectable even at very low tumor fractions.

---

## Workflow overview
For each sample, the pipeline performs:

1. **FastQC / MultiQC** – baseline read quality assessment.
2. **Trim Galore (paired-end)** – adapter and quality trimming for bisulfite reads, including post-trim FastQC.
3. **Bismark alignment (paired-end)** – bisulfite-aware alignment to a prepared reference genome.
4. **deduplicate_bismark** – PCR duplicate removal using bisulfite-aware logic.
5. **bismark_methylation_extractor** – CpG methylation calling, M-bias quality control, and coverage generation.
6. **CpG filtering** – retention of CpGs above a configurable minimum coverage threshold.

---

## Key outputs
All outputs are written under the directory defined by `outdir` (default: `results/`).

- CpG-level methylation coverage files (`*.bismark.cov.gz`)
- M-bias reports for bisulfite conversion and end-repair quality control
- CpG tables filtered by minimum coverage threshold

These outputs are suitable for downstream differential methylation analysis and feature extraction for statistical or machine-learning models.

---

## Inputs expected (not included in this repository)

The pipeline expects the following inputs to be provided by the user:

- Paired-end FASTQ files for each sample
- A sample sheet describing sample identifiers and FASTQ filenames
- A reference genome prepared for Bismark, including a `Bisulfite_Genome/` directory

Input locations and parameters are defined in the configuration file.

---

## Configuration
Pipeline behaviour is controlled via `config/config.yaml`, including:

- Location of FASTQ files
- Output directory
- Path to the Bismark-prepared reference genome
- Minimum CpG coverage threshold
- Number of threads allocated to each step

---

## How to run
From the project root directory, execute:

```bash
snakemake -s workflow/Snakefile --cores <N>

