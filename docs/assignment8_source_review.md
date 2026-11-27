# Assignment 8 source review: chromosome A17 vs W17

## Scope and provenance

These notes summarize the user-supplied **BIOI610 Assignment 8** (Word report and ZIP package) about a pairwise comparison of *Oncorhynchus mykiss* **chromosome** A17 (`OmyA17.fna`) and chromosome W17 (`OmyW17.fna`).

The uploaded FASTA files each contain one sequence record. They are **not entire multi-chromosome genome assemblies**. Do not generalize this chromosome-level analysis to the full rainbow trout genome.

The two uploaded archives named `Assignmnet 8.zip` and `Assignmnet 8(1).zip` were byte-for-byte identical. One archive contained `Omy17.fplot`, `Omy17.rplot`, `Omy17.gp`, `Omy17.png` and a PDF report.

## Recorded computational workflow

1. NUCmer: `nucmer --maxmatch -c 500 -b 500 -l 100 OmyA17.fna OmyW17.fna -p Omy17`
2. Filter: `delta-filter -i 90 -l 100 -m Omy17.delta > Omy17.filtered.delta`
3. Coordinates: `show-coords -THrd Omy17.filtered.delta > Omy17.filtered.coords`
4. SyRI: use the filtered coords, reference FASTA, query FASTA and filtered delta, with prefix `Omy17`.
5. Plotting: the archive contains an actual gnuplot script and forward/reverse plotting data; the final figure was rendered with gnuplot.

The repository's shell script reconstructs the recorded commands into a runnable sequence. It has not been re-executed as part of this GitHub curation.

## Critical reproducibility and interpretation checks

- **Filtering description:** `delta-filter -m` means **many-to-many** filtering. The PDF report describes the filtering as *one-to-one*, which conflicts with the recorded command. Do not silently switch to `-1` without re-running the analysis.
- **NUCmer anchor description:** `--maxmatch` uses all maximal matches, not only matches unique to the reference or query. Some report wording describes these as unique matches.
- **Variant totals:** The Word report lists **62,055** as the number of structural variant events after excluding SNPs and syntenic alignments, but the category counts given in the same document add up to **235,937 excluding SNPs**, with no SYN categories tabulated. Neither total should be described as a verified result until reconciled with the original SyRI outputs and any counting filters.
- **Biological interpretation:** Synteny and rearrangement visualizations support investigation of structural divergence. They do **not**, by themselves, establish that domestication, selection, or sex chromosome evolution *caused* the observed patterns.
- **Missing generated files:** Original delta files, SyRI event output, parameters/tool versions, and a direct command log are not among the supplied materials. Only the documented commands and the exported visualization package were supplied.

## Files not committed

- Original A17/W17 FASTA sequences: approximately 93–94 MB each. Keep outside the repository until provenance and redistribution rights are established.
- Fish protein archive: approximately 82 MB compressed, not necessary for this Assignment 8 figure.
- Enrichment identifier list: appears to be a separate analysis input, not proof of enrichment results.
- Original PDF/DOCX reports: contain personal/student details and unresolved claims; do not publish unchanged.

## Suggested next validation

Recover the final `Omy17` SyRI output files and identify the exact commands used to summarize variant categories. Then recalculate counts, verify the selected reference/query and filtering scheme, and compare the generated plot with the source figure.

Reference: MUMmer documentation, https://mummer4.github.io/manual/manual.html
