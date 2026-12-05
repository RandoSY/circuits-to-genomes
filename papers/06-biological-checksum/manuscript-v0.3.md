# Architectures of Information Integrity

## Computational and biological mechanisms of error detection, verification and repair

Randall S. Young, Ed.S. · Paper 06 · Monograph Chapter 4 · Developmental manuscript v0.3 · 5 December 2026 · Not peer reviewed.

### Abstract

A computer system and a living cell both face the problem of preserving useful information in the presence of errors. Their mechanisms differ. This paper compares the reference used to judge correctness, the detector, the response and the outcome. Published experiments establish molecular integrity mechanisms; two original computational pilots do not support a simple genomic checksum. The distinction between damage to information and damage to its maintenance machinery motivates a bounded discussion of aging and cancer.

### 1. From continuity to integrity

Chapter 3 showed that peroxide management is a functional requirement that may survive changes in molecular implementation. Yet no function can endure indefinitely without adequate maintenance. A digital checksum is a calculated value stored or transmitted with data, whereas molecular integrity can depend on a template, chemical state, geometry or another molecule. These are architectural analogies, not identical mechanisms.

| Computer operation | Biological mechanism | Where the reference resides |
|---|---|---|
| Compare to a trusted copy | Mismatch repair | Complementary template and strand discrimination |
| Restore from redundancy | Homologous recombination | Another DNA template |
| Apply external editing information | Kinetoplastid RNA editing | Guide RNA |
| Inspect and reject malformed information | RNA surveillance | RNA structure and recognition machinery |
| Emit status information | CCA/CCACCA addition | Enzyme-generated terminal sequence |

### 2. Experimental anchor: RNA structural integrity

Wilusz et al. (2011) demonstrated that the CCA-adding enzyme can append CCACCA rather than CCA to susceptible unstable tRNAs and tRNA-like RNAs. In particular, unstable substrates with the appropriate 5′ GG context can refold after the first CCA addition and acquire another CCA. The extended end impairs normal maturation and can direct degradation. CCA normally enables amino acid attachment; it is not merely a digital status bit. The enzyme does not check an arbitrary numerical digest. The 2015 structural study by Kuhn et al. examined how RNA refolding on the enzyme enables surveillance without directly recognizing each damaging mutation.

Published evidence includes biochemical assays and terminal-sequence measurements in the 2011 paper (figures and methods at https://pmc.ncbi.nlm.nih.gov/articles/PMC3273417/) and structural/biochemical experiments in the 2015 paper (https://pmc.ncbi.nlm.nih.gov/articles/PMC4329729/). The latter describes near-complete CCACCA tagging of susceptible unstable GG-starting substrates under the reported conditions, not a universal sensitivity estimate for all RNAs. The associated sequencing dataset is GSE33756 (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE33756). It is an identified independent evidence source, not a new reanalysis.

### 3. Two computational tests of literal checksums

Our first pilot used the human mitochondrial reference NC_012920.1 (16,569 bases), testing modulo-four addition and XOR over preceding bases against the final base of arbitrary 16-, 32-, 64- and 128-base blocks. Eight tests, 999 local-composition-preserving permutations, and positive synthetic controls were used. None passed the adjusted significance threshold (minimum adjusted p = 0.864). Synthetic positive controls passed.

The second pilot used 13 annotated mitochondrial coding regions. Modulo-four and XOR matched 3/13 and 4/13 terminal sense bases respectively; the conditional synonymous-codon controls showed no excess (nominal upper tails 0.357 and 1.000). A published 20-codon circular code favored the correct frame in 12/13 genes, but controls preserving protein sequence and codon counts averaged 11.60/13; the mean frame-margin upper tail was 0.126. These results do not demonstrate a biological verification mechanism. One reference genome and exploratory tests cannot exclude other possible mechanisms. Six annotated CDS have partial terminal stop codons completed through RNA processing; this is established translation biology, not a checksum or transcription terminator.

Full methods, numerical tables, source provenance and scripts remain in the two original pilot records. The monograph incorporates both as supplementary research rather than claiming novelty.

### 4. Aging and cancer: when the maintenance system fails

Genomic instability is a recognized hallmark of aging. DNA damage arises from endogenous chemistry, replication and external exposures; repair pathways, checkpoints, cell death and immune surveillance limit consequences. Persistent damage can impair cells or induce senescence; some alterations are fixed as mutations. Cancer can emerge when a clone acquires advantageous alterations and evades normal constraints. Defective mismatch repair can increase mutation burden and microsatellite instability; this is a concrete example of failure of maintenance machinery. Cancer is not simply old age, and aging is not explained by a single repair defect. Some responses to damage suppress cancer while contributing to tissue decline. No evidence here establishes that CCACCA tagging causes cancer or that our checksum tests predict disease.

### 5. A research program with measurable outcomes

For each candidate integrity mechanism, record the input state, reference, measurable detection event, corrective or rejection action, and independently measured outcome. Use published stable/unstable RNA assay categories and terminal-tag observations to test classification and limits; preserve organism and assay context. Any new computational analysis of GSE33756 must report mapping and coverage limitations, appropriate controls and independent validation. Compare the functional roles with engineered integrity mechanisms without assuming shared physical implementation. This is a proposed next step, not completed biological data analysis.

### References

- Wilusz JE, Whipple JM, Phizicky EM, Sharp PA. tRNAs marked with CCACCA are targeted for degradation. Science (2011). https://pubmed.ncbi.nlm.nih.gov/22076379/
- Kuhn CD et al. On-enzyme refolding permits small RNA and tRNA surveillance by the CCA-adding enzyme. Cell (2015). https://pubmed.ncbi.nlm.nih.gov/25640237/
- Hopfield JJ. Kinetic proofreading. PNAS (1974). https://doi.org/10.1073/pnas.71.10.4135
- Modrich P. Methyl-directed DNA mismatch repair in Escherichia coli. (1988). https://pubmed.ncbi.nlm.nih.gov/3280983/
- Blum B, Bakalara N, Simpson L. A model for RNA editing in kinetoplastid mitochondria. Cell (1990). https://doi.org/10.1016/0092-8674(90)90735-W
- Storici F et al. RNA-templated DNA repair. Nature (2007). https://doi.org/10.1038/nature05720
- Is there an error correcting code in the base sequence in DNA? Biophysical Journal (1996). https://pubmed.ncbi.nlm.nih.gov/8874027/
- Faria LCB et al. Is a genome a codeword of an error-correcting code? PLOS ONE (2012). https://doi.org/10.1371/journal.pone.0036644
- Codon Distribution in Error-Detecting Circular Codes (2016). https://pmc.ncbi.nlm.nih.gov/articles/PMC4810245/
- López-Otín C et al. Hallmarks of aging: an expanding universe. Cell (2023). https://doi.org/10.1016/j.cell.2022.11.001
- Meta-hallmarks of aging and cancer. Cell Metabolism (2023). https://pubmed.ncbi.nlm.nih.gov/36599298/
- NCBI GEO GSE33756: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE33756

Human investigator proposed the checksum inquiry and comparative direction; AI assisted literature retrieval, computation and drafting. No peer review, clinical validation or new molecular mechanism is claimed. Original pilot versions and negative results are retained.

### Research addendum: physical integrity before encoded proofreading
See [Physical integrity without a stored checksum](physical-integrity-v0.1/README.md). Published enzyme-free copying experiments report marked stalling after a mismatch; two 2026 theoretical studies investigate the emergence of error correction from physical dynamics and selection for speed. This connects the origination and integrity chapters without asserting new experimental discovery.
