# Reproducibility guide

This private portfolio documents collaborative BIOI610 coursework. The newly authored counting utility uses Python 3 and the standard library only. Original input data are not deposited; obtain authorized copies and retain the original filenames. The complete historical analysis has not been rerun.

## Recalculate annotation feature counts

From the repository root:

```bash
python scripts/count_annotation_features.py /path/to/Brain_A17.gtf /path/to/Brain_W17.gtf > transcript_counts.tsv
python scripts/count_annotation_features.py /path/to/long_OmyA17_merged_matched_annotations.gff /path/to/long_OmyW17_merged_matched_annotations.gff > merged_counts.tsv
python -m unittest discover -s tests
```

The script counts exact third-column feature labels and checks nine-column structure; it does not verify coordinates, parent-child relationships, or unique genes. Compare outputs against the recorded summaries. Tests use synthetic data and do not require coursework files.

## Historical workflow order

1. Noncoding RNA: barrnap, MAKER/snoscan.
2. RNA-seq alignment and transcript assembly: HISAT2, SAMtools, StringTie.
3. Gene models and homology transfer: AUGUSTUS, Liftoff, minimap2.
4. Transcript extraction and protein prediction: gffread, GeneMarkS-T.
5. Protein similarity and enrichment: BLAST+, ShinyGO.
6. Structural comparison: MUMmer, SyRI.
7. Pangenome graph: PGGB, ODGI, Bandage.

These stages are documented, not a single validated executable workflow. Confirm accessions for both chromosomes, read identifiers, input checksums, tool versions, scheduler resources and chromosome-specific intermediate filenames before rerunning. GeneMarkS-T requires its own authorized installation/license. The recovered reference accession is GCF_013265735.2.

## Release checks

Confirm course sharing policy and individual contributions; remove private paths and credentials; obtain permission for shared code, figures and datasets; reconcile conflicting merged totals; verify enrichment identifiers and graph outputs. No public release is implied.
