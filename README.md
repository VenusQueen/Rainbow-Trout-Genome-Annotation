# Comparative Genomics and Annotation of Rainbow Trout Chromosome 17

**Tasnim Ansari | University of Maryland | BIOI610 Genome Annotation, Fall 2025**

Academic portfolio documenting collaborative coursework comparing wild (OmyW17) and domesticated (OmyA17) rainbow trout chromosomes using transcript evidence, gene prediction, homology transfer, functional annotation and comparative genomics.

## Selected results

| Annotation output | OmyA17 | OmyW17 |
|---|---:|---:|
| StringTie transcript feature records | 12,579 | 13,240 |
| StringTie exon feature records | 36,084 | 37,544 |
| AUGUSTUS gene feature records (specific recovered GFFs) | 116 | 179 |
| Merged matched annotation feature rows | 45,446 | 50,165 |
| Merged matched annotation gene feature records | 13,126 | 14,418 |
| Assignment 2 snoRNA predictions (reported) | 479 | 1,699 |

Counts are documented in the computational results summaries; they refer to specific files and stages, not unique validated genes or a biological comparison of gene content. Earlier working notes reported different merged totals (51,512 and 50,172); those are not reconciled with the source annotation files.

## Workflow and evidence

| Stage | Tools | Documentation |
|---|---|---|
| Noncoding RNA | barrnap, MAKER, snoscan, R | [Assignment 2](docs/assignment2_noncoding_rna.md) |
| RNA-seq and gene prediction | HISAT2, SAMtools, StringTie, AUGUSTUS | [Annotation counts](results/recovered_annotation_counts.tsv), [Transcript results](results/recovery_part2_summary.md) |
| Homology transfer and transcript mapping | Liftoff, minimap2, AGAT | [Source inventory](docs/bioi610_source_inventory.md) |
| Protein prediction and similarity search | gffread, GeneMarkS-T, BLAST+ | [Source inventory](docs/bioi610_source_inventory.md) |
| Functional annotation | BLASTp, ShinyGO | [Classwork 7](docs/classwork7_functional_annotation.md) |
| Structural variation | MUMmer, SyRI, gnuplot | [Command workflow](scripts/run_assignment8_structural_variants.sh), [Review](docs/assignment8_source_review.md), [Plot configuration](plots/Omy17.gp) |
| Pangenome graph analysis | PGGB, ODGI, Bandage | [Source inventory](docs/bioi610_source_inventory.md) |

## Reference and computing environment

Reference package: *Oncorhynchus mykiss*, Arlee isolate, USDA_OmykA_1.1, [GCF_013265735.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013265735.2/), BioProject PRJNA623027. Exact comparison chromosome accessions and read provenance still need confirmation. Coursework used Linux, Conda and SLURM on UMD Zaratan.

## Reproducibility and limitations

This repository is a private, documented portfolio of comparative genomics coursework, not an end-to-end validated pipeline. Raw input files, complete tool versions, selected scripts, original figures and final pangenome and enrichment outputs are not deposited. The historical workflows have not been rerun. Annotation counts cannot alone establish biological copy-number differences, annotation quality or orthology. Original shared materials require permission before redistribution. Individual contributions should be established before public release; other contributors' personal identifiers are excluded from this portfolio summary.

## Portfolio

**Tasnim Ansari** — M.S. Bioinformatics & Computational Biology, University of Maryland, College Park.

[Research website](https://venusqueen.github.io/) · [LinkedIn](https://www.linkedin.com/in/tasnimansari12/)

## Validation and reusable analysis

- [Feature counting utility](scripts/count_annotation_features.py)
- [Synthetic tests](tests/test_count_annotation_features.py)
- [Comparison plotting script](scripts/plot_comparative_counts.py)
- [Reproducibility guide](docs/reproducibility.md)
- [Local validation results](docs/validation_results.md)

Both equivalent local synthetic tests passed; all eight selected feature counts matched source annotation files. Full workflow reproduction and public release review remain pending.

## Comparative figures

Comparative figures summarize feature counts from the original annotation outputs.

![StringTie transcript and exon counts](figures/stringtie_comparison.svg)

![Merged annotation gene and feature row counts](figures/merged_comparison.svg)
