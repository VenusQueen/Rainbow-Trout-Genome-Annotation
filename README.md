# Comparative Genomics and Annotation of Rainbow Trout Chromosome 17

**Tasnim Ansari | University of Maryland | BIOI610 Genome Annotation | Fall 2025**

## Background

I explored comparative genome annotation and structural variation in chromosome 17 of wild (OmyW17) and domesticated (OmyA17) rainbow trout (*Oncorhynchus mykiss*) as part of my graduate coursework in Bioinformatics and Computational Biology. This collaborative project brought together RNA-seq analysis, gene prediction, homology-based annotation, functional annotation and pangenome graph analysis.

My interest in this project is how different sources of computational evidence can be integrated to characterize genomic features, and how annotation methods influence the interpretation of differences between assemblies.

## Objectives

- Compare transcript and gene-model annotations across the two chromosomes.
- Examine noncoding RNA predictions and their genomic distributions.
- Integrate transcript evidence, gene prediction and homology-based annotation.
- Explore structural variation through sequence alignment and graph-based approaches.

## Computational methodology

| Analysis | Tools | Methods and results |
|---|---|---|
| Noncoding RNA annotation | barrnap, MAKER, snoscan, R | [Noncoding RNA analysis](docs/assignment2_noncoding_rna.md) |
| RNA-seq alignment and transcript assembly | HISAT2, SAMtools, StringTie | [Transcriptomic results](results/recovery_part2_summary.md) |
| Gene prediction | AUGUSTUS | [Annotation statistics](results/recovered_annotation_counts.tsv) |
| Homology transfer and transcript mapping | Liftoff, minimap2, AGAT | [Workflow documentation](docs/bioi610_source_inventory.md) |
| Protein prediction and similarity search | gffread, GeneMarkS-T, BLAST+ | [Workflow documentation](docs/bioi610_source_inventory.md) |
| Functional annotation and enrichment | BLASTp, ShinyGO | [Functional annotation](docs/classwork7_functional_annotation.md) |
| Structural variation | MUMmer, SyRI, gnuplot | [Analysis commands](scripts/run_assignment8_structural_variants.sh), [Methods and limitations](docs/assignment8_source_review.md) |
| Pangenome analysis | PGGB, ODGI, Bandage | [Graph workflow documentation](docs/bioi610_source_inventory.md) |

## Results

| Annotation metric | OmyA17 (domesticated) | OmyW17 (wild) |
|---|---:|---:|
| StringTie transcript records | 12,579 | 13,240 |
| StringTie exon records | 36,084 | 37,544 |
| AUGUSTUS gene records | 116 | 179 |
| Merged matched annotation feature rows | 45,446 | 50,165 |
| Merged matched annotation gene records | 13,126 | 14,418 |
| snoRNA predictions (reported in Assignment 2) | 479 | 1,699 |

The values refer to specific annotation files and workflow stages. They are feature counts rather than estimates of unique, experimentally validated genes.

### Transcript assembly

![StringTie transcript and exon counts](figures/stringtie_comparison.svg)

*Figure 1. Comparison of transcript and exon feature counts in the StringTie annotation outputs for OmyA17 and OmyW17.*

### Integrated genome annotation

![Merged annotation gene and feature row counts](figures/merged_comparison.svg)

*Figure 2. Gene-feature records and total feature rows in the merged matched annotation files.*

## Discussion

The OmyW17 outputs contain more transcript, exon and merged annotation records than the corresponding OmyA17 outputs. The noncoding RNA analysis also reported more predicted snoRNAs in OmyW17.

These differences are interesting, but I would not interpret annotation counts alone as evidence of biological copy-number differences. Assembly fragmentation, sequence divergence, evidence availability and annotation parameters can influence the number of predicted features. Additional sequence-level comparisons, read-depth evidence and independent annotation validation would be needed to distinguish these explanations.

## Data and computational environment

- Organism: *Oncorhynchus mykiss*
- Reference package: USDA_OmykA_1.1 (Arlee isolate), [GCF_013265735.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013265735.2/)
- Reference BioProject: PRJNA623027
- Computing environment: UMD Zaratan HPC, Linux, Conda and SLURM

The reference accession identifies the reference package used in the coursework documentation; the exact accessions of both comparison chromosomes and RNA-seq read identifiers remain to be confirmed.

## Reproducibility

This portfolio includes supplementary analysis utilities and documentation prepared after the original coursework:

- [Annotation feature counting](scripts/count_annotation_features.py)
- [Comparative visualization](scripts/plot_comparative_counts.py)
- [Unit tests](tests/test_count_annotation_features.py)
- [Reproducibility guide](docs/reproducibility.md)
- [Validation results](docs/validation_results.md)

Two equivalent local synthetic tests passed, and eight selected annotation counts matched the source files. The complete historical workflow has not been rerun. Earlier working notes reported different merged totals (51,512 and 50,172), which remain to be reconciled with the specific files summarized here. Full enrichment and pangenome outputs, raw inputs and complete software versions are not included.

## Project context

Collaborative graduate coursework, BIOI610, University of Maryland. This repository is my academic portfolio presentation of the project, rather than a claim of sole authorship. Shared source materials are excluded pending redistribution permission and individual contribution review.

## About me

**Tasnim Ansari**  
M.S. Bioinformatics & Computational Biology  
University of Maryland, College Park

[Research website](https://venusqueen.github.io/) · [LinkedIn](https://www.linkedin.com/in/tasnimansari12/)
