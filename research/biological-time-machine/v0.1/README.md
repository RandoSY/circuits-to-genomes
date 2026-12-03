# DNA: The Biological Time Machine — v0.1
**Project ATLAS / Circuits to Genomes · Biomathematical capstone · 3 December 2026**

Can surviving genetic information reveal events before recorded history? Start with a few mitochondrial genomes, measure differences, then challenge the claim of a major late-Neanderthal maternal-lineage turnover. This is a new companion investigation, not a fifth paper or a completed replication.

## Plain-English Quick Start
Read [QUICK_START.md](QUICK_START.md) or the [illustrated web field guide](https://randosy.github.io/project-atlas/atlas/biological-time-machine/quick-start.html) before installing software.

[Download the original four-page field guide (PDF)](DNA-The-Biological-Time-Machine-Guide.pdf).

## Start here (Windows or Linux)
Install Python 3, NumPy, Biopython and MAFFT (available via conda-forge/bioconda or WSL). Ensure mafft is on PATH.
```sh
python -m pip install numpy biopython
python lab.py selftest
python lab.py fetch
mafft --auto --adjustdirectionaccurately raw.fa > aligned.fa
python lab.py analyze aligned.fa
```
On Windows PowerShell 5 use WSL or cmd.exe for MAFFT redirection (avoid UTF-16 output). The fetch command records exact accessions, sequence lengths and SHA-256 of each FASTA response in manifest.json. Reference panel: modern human NC_012920.1, Neanderthals AM948965 and FM865407–FM865411, Denisovan FR695060. Four March 2026 candidates PZ099884–PZ099887 are optional via fetch --extended; confirm records and metadata before population analysis. Align mitochondrial circular genomes with a common origin/strand and inspect alignment, especially the control region. MAFFT is an initial alignment, not a guarantee of homologous coordinates. Never compare unaligned raw genomes by index. Inspect ambiguity, gaps and duplicate specimens.

## Capture → Analyze → Publish
1. Predict which mitochondrial sequences cluster before looking. Use the browser exhibit's explicitly synthetic practice sequences; then import a real aligned FASTA.
2. Calculate mismatches / mutually callable A,C,G,T positions. Record denominator, coverage and exclusions (default minimum 80% aligned columns). Compare results using alternate masks and alignment settings. Do not count N or gaps as substitutions.
3. Build the descriptive neighbor-joining tree (tree.nwk). Unrooted, not time-calibrated; negative branches may occur; use IQ-TREE with model selection and resampling for formal phylogenetic analysis.
4. Independently assemble age/site/individual metadata from published supplements. Predeclare older/younger bins and age uncertainty policy; no inferred dates from sequence IDs. Compare mean within-bin pairwise distances, resample individuals not pairs, balance sample size/site, repeat excluding each site and with/without divergent lineages. Use the browser bottleneck simulation to explore genetic drift, not to date the real event.
5. For the research-level extension reproduce the PNAS dated phylogeny with its alignment/masking, substitution model and clock priors (BEAST). Add Nature data with deduplication. Report null results, alternative scenarios, sampling bias, uncertainty and sensitivity. mtDNA is maternal ancestry only; cannot independently establish total population size, climate causality or extinction.

## CUDA: same result, different architecture
```sh
python -m pip install numba
python lab.py selftest --cuda
python lab.py analyze aligned.fa --cuda
python lab.py bench --samples 64 128 256 512 --length 16569 --cuda
```
Use a compatible NVIDIA driver, toolkit and Numba CUDA environment. For the Maxwell Quadro M4000 (compute capability 5.2), choose a stack that still targets sm_52; do not assume current CUDA 13 or latest packages support it. CUDA 12.x-era compatibility must be verified. CPU baseline uses NumPy vector operations; the GPU gives one block to each pair and reduces counts in shared memory. Verify both integer counts for every pair before accepting timing. Bench uses seeded synthetic ACGTN data, not ancient DNA; reports host-to-host GPU time including transfers, after warmup, and CPU wall time. Small real panels may favor CPU. No GPU speedup claimed until measured. No biological significance attaches to synthetic performance results.

## Evidence and sources
- PNAS (2026), DOI 10.1073/pnas.2520565123: https://pmc.ncbi.nlm.nih.gov/articles/PMC13037871/ ; ENA https://www.ebi.ac.uk/ena/browser/view/PRJEB90662
- Nature (2026), DOI 10.1038/s41586-026-10625-1: https://www.nature.com/articles/s41586-026-10625-1 ; ENA https://www.ebi.ac.uk/ena/browser/view/PRJEB98484 . Couvin mtDNA belongs to a divergent lineage with Thorin; include it when testing the dominant-lineage interpretation.
- Reference panel documented in https://pmc.ncbi.nlm.nih.gov/articles/PMC5509035/
- MAFFT https://mafft.cbrc.jp/alignment/software/ ; IQ-TREE https://github.com/iqtree/iqtree3 ; BEAST https://www.beast2.org/

## Release status
Initial source and browser teaching lab. No newly fetched ancient sequences or empirical bottleneck result in this release. Run selftest and record environment, input hashes, commands, sample exclusions and results before publication. Real dataset acquisition and physical GPU timing remain investigator tasks.
