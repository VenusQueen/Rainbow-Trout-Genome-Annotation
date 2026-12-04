# Assignment 2: Comparative noncoding RNA annotation

BIOI610, September 2025. Collaborative coursework; this portfolio summary documents the group analysis without personal identifiers of other contributors. Individual contributions and redistribution permissions remain to be confirmed.

## Methods
Compare wild OmyW17 and domesticated OmyA17 chromosome 17 using barrnap rRNA predictions and MAKER/snoscan snoRNA predictions. Parse GFF3 coordinates for lengths and feature midpoints. Use R for chromosome feature maps and comparative counts. C/D-box classification was based on reported motif evidence; Rfam was not run.

## Reported results

| Feature | OmyA17 | OmyW17 |
|---|---:|---:|
| rRNA | 3 | 4 |
| snoRNA | 479 | 1699 |

Wild-to-domesticated snoRNA prediction count ratio: 3.55. Reported 5S cluster positions were approximately 36.75 Mb (wild) and 43.32 Mb (domesticated). The report's Figure 1 shows feature midpoint maps and comparative counts.

## Limitations
These are assignment-specific predictions, not counts of independently verified genes. Copy-number differences and assembly fragmentation are alternative explanations; read-depth, alignment and Rfam validation were proposed but not demonstrated. The report's discussion gives a 28S fragment length range extending to 1,112 bp, inconsistent with the tabulated maximum rRNA length of 815 bp; reconcile against original GFF3 before reporting that range. Original R scripts and feature-specific input GFF3 files are needed for reproduction. The report and embedded figures have not been uploaded pending sharing permission. No rerun was performed.
