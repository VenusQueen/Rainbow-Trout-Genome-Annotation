# Comparative Genome Annotation of Rainbow Trout Assemblies

**University of Maryland | BIOI610 Genome Annotation**

A coursework research project comparing annotation workflows and outputs for two rainbow trout genome assemblies, **OmyA17** and **OmyW17**. The project explored how transcript evidence, homology-based transfer, and ab initio gene prediction contribute to genome annotation.

> **Repository status:** Documentation in progress. This repository currently contains a project overview only. Original scripts, workflow logs, summary tables, and figures will be added after source-file review and sharing-permission checks. It is not yet a fully reproducible pipeline.

## Research questions

- How do different annotation strategies contribute gene-model evidence for the two assemblies?
- How do transcript-supported and transferred annotations differ across assemblies?
- What quality-control and comparison steps are needed before interpreting differences in annotation counts?

## Computational workflow

The coursework workflow involved:

1. **RNA-seq evidence:** Align sequencing reads with HISAT2 and reconstruct transcripts with StringTie.
2. **Homology-based annotation:** Transfer existing annotations with Liftoff.
3. **Ab initio prediction:** Evaluate gene predictions with AUGUSTUS and GeneMark-related tools.
4. **Annotation processing:** Inspect, combine, and format evidence using tools such as AGAT and BLAST+.
5. **Assembly comparison:** Explore whole-genome relationships and structural differences using MUMmer, SyRI, and ODGI.
6. **HPC execution:** Manage files and computational jobs in a Linux environment on the University of Maryland's Zaratan cluster.

These steps summarize the project scope; executable commands and parameters have not yet been deposited here.

## Verified source material: Assignment 8 structural variation

The uploaded BIOI610 Assignment 8 documents a **chromosome A17 versus W17** comparison using NUCmer/MUMmer, delta-filter, SyRI, and gnuplot. Its source figure and plotting instructions were inspected. This is a chromosome-level analysis, distinct from the genome annotation workflow discussed above.

- [Recorded command workflow](scripts/run_assignment8_structural_variants.sh)
- [Source review and methodological cautions](docs/assignment8_source_review.md)
- [Original gnuplot configuration](plots/Omy17.gp)

**Status:** source commands have been reconstructed and documented, but the analysis has not been rerun. Original SyRI output and count-derivation files are needed to verify structural-variant totals. The README deliberately does not repeat an unverified total.

## Reported project outputs (verification pending)

Earlier project notes record final merged annotation counts of **51,512 for OmyA17** and **50,172 for OmyW17**. These numbers are included as *working project records*, not independently verified public benchmark results. They will be reconciled against final GFF/GTF files, run logs, and the submitted course report before this repository is made public.

**Important:** Annotation counts alone do not establish relative biological gene content or annotation quality. Differences may reflect evidence sources, merging criteria, duplicate models, and pipeline settings.

## Tools and skills

- **Alignment and transcriptomics:** HISAT2, StringTie
- **Gene annotation:** Liftoff, AUGUSTUS, BLAST+, AGAT, GeneMark-related tools
- **Assembly comparison:** MUMmer, SyRI, ODGI
- **Computing:** Linux, HPC, shell-based workflows, reproducible file organization

## Planned repository organization

```text
docs/          # Methods, data provenance, project report, validation notes
scripts/       # Reviewed, shareable analysis and workflow scripts
results/       # Non-sensitive summary tables and selected figures
environment/   # Tool versions and reproducibility instructions
```

These folders are a proposed structure and are **not yet present**.

## Data provenance and sharing

This project used course-provided and/or research-associated sequencing and reference resources. Exact dataset identifiers, licenses, and redistribution permissions must be confirmed before uploading any underlying data. Large raw sequencing files and potentially restricted materials should not be committed to GitHub.

## Author

**Tasnim Ansari**  
M.S. Bioinformatics & Computational Biology, University of Maryland, College Park  
[LinkedIn](https://www.linkedin.com/in/tasnim-ansari-61b356145/) · [Research Website](https://venusqueen.github.io/)
