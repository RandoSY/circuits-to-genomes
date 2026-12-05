# Boundary-aware audit: checksums versus reading-frame redundancy

Paper 06 companion experiment · 5 December 2026 · v0.2 working research

## Question
Does biological sequence carry verification information beyond its decoded protein? Unlike arbitrary-block checksums, this audit uses annotated coding boundaries. It tests two explicit checksums on the final sense nucleotide and a published circular-code reading-frame statistic. These are distinct hypotheses: a frame signal is not a payload checksum.

## Prior art
- 1996, *Is there an error correcting code in the base sequence in DNA?* https://pubmed.ncbi.nlm.nih.gov/8874027/ — no simple linear code in the examined genes.
- Faria et al. 2012, *Is a genome a codeword of an error-correcting code?* https://doi.org/10.1371/journal.pone.0036644 — mathematical Hamming-code correspondences; not proof of cellular use.
- *Codon Distribution in Error-Detecting Circular Codes* (2016), https://pmc.ncbi.nlm.nih.gov/articles/PMC4810245/ — the X circular code and reading-frame recognition.
- *Forbidden codon combinations in error-detecting circular codes*, https://doi.org/10.1007/s12064-024-00431-6 — recent extensions of circular-code theory.
- *Circular code motifs in the ribosome*, https://pubmed.ncbi.nlm.nih.gov/31506380/ — evolutionary/mechanistic hypothesis, not established checksum.
- *The tRNA identity landscape for aminoacylation and beyond* (2023), https://doi.org/10.1093/nar/gkad007 — separate identity and antideterminant elements; another established fidelity analogy.
- *Nonstop mRNAs generate a ground state of mitochondrial gene expression noise* (2022), https://pmc.ncbi.nlm.nih.gov/articles/PMC9674279/ — six human mitochondrial mRNAs require stop completion adjacent to tRNA boundaries.
- *Improved annotation of protein-coding genes boundaries in metazoan mitochondrial genomes* (2019), https://pmc.ncbi.nlm.nih.gov/articles/PMC6847864/ — caution about boundary and stop annotation.
- NCBI genetic code table 2: https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi — vertebrate mitochondrial code.

This is a targeted bibliography, not an exhaustive systematic review or claim of novelty.

## Data and method
NC_012920.1: 16569 bp. The GenBank copy (https://github.com/lmtani/wf-human-mito/blob/HEAD/NC_012920.1.gb, Git blob f7e33de99247cbfc9f1ffe117d98c13277b1866d) was checked against the exact archived FASTA (https://github.com/RandoSY/circuits-to-genomes/blob/5dc1f4cd0651896aafbba8578727b8cecdb7229e/papers/05-artificial-perception/v0.1/NC_012920.1.fa, blob 35c2cc3e2d606ab2457dc32ea07dcd3a825495e1); sequences identical. The 13 CDS coordinate annotations are preserved separately. Reverse-complement ND6; remove the annotated terminal full or partial codon; apply vertebrate mitochondrial genetic code to the remaining sense codons. No sequence design or experimental modification is involved. Test A=0,C=1,G=2,T=3 modulo-four sum and XOR of all preceding sense bases against the last sense nucleotide. Test the known 20-codon X circular code by measuring occupancy in each of three reading frames; compare frame 0 against the larger shifted-frame occupancy, averaging the margin over genes. Under 999 conditional computational shuffles, permute existing synonymous codons only among positions for the same amino acid within each gene. This holds amino-acid sequence and per-gene codon counts fixed, but not all RNA structural/positional constraints. No randomized biological sequences are distributed. Single reference, genes overlap, no independent evolutionary replication; nominal tails are exploratory, not confirmatory.

## Computed results
| Outcome | Observed | Conditional null mean | Nominal upper-tail fraction |
|---|---:|---:|---:|
| Mean correct-frame margin | 14.14% | 13.62% | 0.126 |
| Genes with correct frame highest | 12/13 | 11.60/13 | 0.600 |
| Modulo-four final sense-base match | 3/13 | 2.21/13 | 0.357 |
| XOR final sense-base match | 4/13 | 4.00/13 | 1.000 |

Pooled X code occupancy in frames 0, +1, +2: 42.89%, 24.44%, 25.00%. See results.json for per-gene results and null quantiles. Because synonymous rearrangements preserve the full gene's base multiset, the checksum tests can be invariant or strongly constrained by the last base and composition. These controls diagnose this limitation; they cannot establish a biological mechanism. The circular-code statistic is a separate, already published idea. A frame bias may arise from codon usage and protein sequence without a biological error detector. No newly discovered checksum or biological mechanism is claimed.

## Concrete boundary observation
Six CDS records in this annotation end with an incomplete terminal T or TA; polyadenylation can complete the RNA stop UAA. This is documented biology, not a new finding, and is translation termination, not transcription termination. It illustrates boundary information provided by a processing operation rather than fully stored in DNA.

## Next scientific gate
Use multiple independently sampled mitochondrial and nuclear lineages with frozen annotation and candidate statistics. Test predictive information at annotated boundaries beyond amino-acid constraints, codon composition, phylogeny, local sequence and RNA processing. Establish externally measured evidence of error detection before making a biological checksum claim. Publish failed hypotheses.

## Reproduce
Download the pinned FASTA linked above; use Node.js 18+ with `node boundary-audit.cjs NC_012920.1.fa annotations.json > reproduced.json`. The core analysis was executed in JavaScript; the standalone wrapper has not been independently executed. Compare results.json. Human investigator originated the checksum inquiry; AI assisted calculations, code, literature search and drafting.
