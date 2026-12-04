# Classwork 7: Functional annotation and enrichment

BIOI610 coursework source review, OmyW17. Historical commands are summarized below; collaborator account paths and course-provided reference data are withheld. Authorship and sharing permissions remain pending.

## Recorded workflow

1. Index OmyW17.fna using samtools faidx.
2. Extract transcripts from long_OmyW17_merged_matched_annotations.gff using gffread.
3. Predict coding sequences and proteins using GeneMarkS-T (direct strand, GFF output).
4. Build a BLAST protein database from the course-provided Ref_proteins.faa.
5. Search predicted proteins with BLASTp (E-value 1e-10, 8 threads, maximum 5 targets, tabular format 6).
6. Sort by query and descending bit score (column 12); retain the first row per query.
7. Extract subject identifiers (column 2) and submit to ShinyGO using rainbow trout as the species.

## Recorded commands (portable excerpts, not an independently tested pipeline)

```bash
samtools faidx OmyW17.fna
gffread -w OmyW17_transcripts.fa -g OmyW17.fna long_OmyW17_merged_matched_annotations.gff
perl "$GMST_SCRIPT" --strand direct --format GFF --output OmyW17_proteins --faa --fnn OmyW17_transcripts.fa
makeblastdb -in Ref_proteins.faa -dbtype prot -out blastdb
blastp -query OmyW17_proteins.faa -db blastdb -evalue 1e-10 -num_threads 8 -max_target_seqs 5 -outfmt 6 -out query.blast
sort -k1,1 -k12,12nr query.blast | awk '!seen[$1]++' > best_hits.blast
awk '{print $2}' best_hits.blast > ids_for_enrichment.txt
```

## Reported outputs

| Output | Rows reported in source |
|---|---:|
| query.blast | 9565 |
| best_hits.blast | 1410 |
| ids_for_enrichment.txt | 1410 |

The previous inventory records 284 distinct identifiers in the supplied enrichment list. Matching row counts are consistent with the Classwork 7 notes but do not independently establish file provenance. Deduplicate subject IDs and validate identifier namespace, species, gene mapping, and enrichment background. Tied bit scores may need explicit tie-breaking. A best similarity hit alone does not establish orthology or function. No enrichment results, original BLAST tables, or reference database were supplied for this step; no pathway significance is claimed. The original workflow has not been rerun.
