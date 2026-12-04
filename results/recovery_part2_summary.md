# Transcriptomic and Protein Annotation Results

Counts directly computed from supplied archive, not an independent pipeline rerun.

| File | Record type | Count |
|---|---|---:|
| Brain_A17.gtf | transcript feature | 12579 |
| Brain_W17.gtf | transcript feature | 13240 |
| Brain_A17.gtf | exon feature | 36084 |
| Brain_W17.gtf | exon feature | 37544 |
| A17_str_prot.faa | FASTA record | 4023 |
| W17_str_prot.faa | FASTA record | 4241 |
| A17_aug_prot.faa | FASTA record | 136 |
| W17_aug_prot.faa | FASTA record | 182 |

GTF counts use exact third-column feature labels; FASTA counts use header lines. These files represent specific recovered outputs and must not be conflated with earlier AUGUSTUS outputs or interpreted as unique validated genes.

## Reference provenance
The supplied NCBI dataset catalog and summary identify rainbow trout (Oncorhynchus mykiss), Arlee isolate, assembly USDA_OmykA_1.1, RefSeq GCF_013265735.2, annotation release 101, BioProject PRJNA623027, BioSample SAMN14537335. Reference link: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_013265735.2/ . This identifies the recovered reference package, not necessarily both comparison chromosome assemblies.

## Additional source material
The archive includes A17/W17 annotation-support TSVs, structure summaries, a SLURM script, Assignment 8 DOCX and PDF, and salmon enrichment identifiers. Support tables have BLAST-like fields and additional columns; their exact schema and provenance require review before interpretation. Raw files, reports, figures and collaborator-specific paths are not redistributed here. Individual contributions and permissions remain to be established. No end-to-end rerun performed.
