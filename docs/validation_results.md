# Validation results

Local validation used a recreated copy of the repository counting function and equivalent synthetic tests (not a GitHub Actions run). Both tests passed: exact feature labels including embedded FASTA termination, and rejection of malformed rows.

| Input | Metric | Observed |
|---|---|---:|
| Brain_A17.gtf | transcript | 12579 |
| Brain_A17.gtf | exon | 36084 |
| Brain_W17.gtf | transcript | 13240 |
| Brain_W17.gtf | exon | 37544 |
| long_OmyA17_merged_matched_annotations.gff | all feature rows | 45446 |
| long_OmyA17_merged_matched_annotations.gff | gene | 13126 |
| long_OmyW17_merged_matched_annotations.gff | all feature rows | 50165 |
| long_OmyW17_merged_matched_annotations.gff | gene | 14418 |

All eight values matched the documented summaries. Equivalent plotting code generated two PNG figures locally. Original data and PNGs are not committed. This validates feature counting, not full annotation quality or end-to-end pipeline reproduction.
