# BIOI610 source inventory and validation

Private coursework review; sharing and contributor attribution remain pending. The supplied shell notes contain another contributor's account paths and are not deposited verbatim. The original GFF files and enrichment list are withheld pending provenance and redistribution review.

## Workflow materials reviewed

| Source | Scope |
|---|---|
| Homework 3 | HISAT2, SAMtools, AUGUSTUS and StringTie |
| Classwork 4 | Liftoff, minimap2, alignment conversion |
| Classwork 5 | gffread, transcript extraction and GeneMarkS-T |
| Classwork 6 | spliced BAM conversion, predicted proteins and BLASTp against five fish species |
| Classwork 8 | NUCmer, delta-filter, SyRI and plotting |
| Classwork 9 | PGGB, ODGI and graph-based variant extraction |

## Direct counts from supplied merged matched annotation GFF files

| Feature | OmyA17 | OmyW17 |
|---|---:|---:|
| gene | 13126 | 14418 |
| exon | 13968 | 15678 |
| transcript | 9181 | 9364 |
| CDS | 4158 | 4127 |
| mRNA | 3768 | 3752 |
| snoRNA | 506 | 1725 |
| tRNA | 324 | 681 |
| snRNA | 162 | 108 |
| three_prime_UTR | 118 | 134 |
| five_prime_UTR | 108 | 130 |
| lnc_RNA | 23 | 42 |
| rRNA | 4 | 6 |
| Total feature rows | 45446 | 50165 |

Counts are based on exact third-column GFF feature labels, excluding comments and blank lines. All observed feature rows had nine tab-separated columns; this does not establish full GFF validity, unique gene loci or biological completeness. These particular files must not be assumed to match earlier reported merged counts without provenance reconciliation.

The OmyW17 enrichment list contains 1,410 entries and 284 distinct IDs. Deduplicate and verify organism, ID namespace, mapping and background before enrichment testing.

## Reproducibility limitations

The shell files are historical command notes, not tested standalone pipelines. Original reference and read files, software versions, job scripts, contributor permissions and some intermediate outputs are missing. Classwork 8 and 9 contain reported results that were not independently rerun. Do not use unrestricted grep substring counts as unique gene or transcript counts. Resolve chromosome-specific filenames and graph path parameters before rerunning. No third-party license keys or personal cluster paths are included here.
