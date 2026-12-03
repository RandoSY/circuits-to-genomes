# Validation checkpoint — 3 December 2026

Code revision: fe7b9456ed392bbc420f47f36008d6bc9ff0eb4d.

## Executed locally (extracted calculation functions)
- CPU known-answer pairs: mismatch/callable counts (1,4), (0,3), (1,3).
- Biopython neighbor-joining construction: three expected terminals.
- CUDA simulator initially returned incorrect counts because both shared arrays were declared on one source line. Separate allocation lines and global CUDA binding corrected simulator behavior.
- Corrected CUDA simulator matched all 3 known-answer pairs.
- Five seeded synthetic sequences of 257 columns (ACGT, N, gap): all 10 pairs matched independent scalar counts exactly, and CUDA simulator matched all 10 CPU counts.
- Physical GPU execution and end-to-end execution of the entire repository script have not been verified. Simulator timing is not hardware performance.

## Acquisition and provenance
The primary PNAS article is https://pubmed.ncbi.nlm.nih.gov/41871253/ (electronic publication 23 March 2026; issue 31 March). The study reports 10 new mtDNA sequences alongside 49 published mtDNAs. The published accession series PZ099884–PZ099887 is identified in the paper. The later Nature study https://doi.org/10.1038/s41586-026-10625-1 documents divergent Couvin/Thorin maternal ancestry. Verify each accession and specimen identity independently before counting individuals.
An attempted NCBI FASTA acquisition from the local execution environment failed because DNS/network access was unavailable. No biological result is claimed. Run fetch on a network-enabled investigator workstation, preserve the manifest, then reconcile dates, sites, duplicate specimens and callable-site masks against published supplements.
