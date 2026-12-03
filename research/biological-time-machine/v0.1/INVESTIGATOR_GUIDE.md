# Investigator guide — DNA: The Biological Time Machine

**Purpose:** reconstruct information from physical evidence, not reproduce a headline. This is the biomathematical capstone of Project Atlas. The first reference-panel experiment and the full demographic question are separate levels of evidence.

## First visit (15–30 minutes)
Open the [Atlas laboratory](https://randosy.github.io/project-atlas/atlas/biological-time-machine/). Read the fossil-to-sequence story. Move the fragment slider, record which positions are unresolved, and explain why a consensus is not proof of authenticity. Compare the synthetic sequences. Predict the closest pair before opening Compare. Change the number of founders in the population simulation and compare its measured average to the exact expectation, 8 × (1 − (7/8)^n). Explain why this is a simple sampling model, not a Neanderthal population estimate.

## Reference-panel investigation (60–120 minutes)
Install Python 3.11, MAFFT, NumPy and Biopython. In this directory run:
```
python -m pip install numpy==1.26.4 biopython==1.84
python lab.py selftest
python acquire_panel.py
mafft --auto --adjustdirectionaccurately raw.fa > aligned.fa
python lab.py analyze aligned.fa
python summarize_panel.py
```
Use cmd or WSL for redirection on Windows PowerShell 5. Inspect manifest.json and verify each accession, specimen identity, length and provenance. Import aligned.fa into the browser, not raw.fa. Compare its counts to distances.csv. Open tree.nwk in a Newick viewer, inspect its labels and explain why an unrooted neighbor-joining tree is not a calibrated historical timeline. Re-run with 90% and 95% callable thresholds; retain each result separately. Check circular origin, alignment and missingness before interpreting relationships.

**Keep:** raw and aligned FASTA, manifest, MAFFT version, distances.csv, tree.nwk, panel-summary.json, and a brief evidence-based interpretation. An eight-genome convenience panel is not a test of the bottleneck hypothesis.

## CUDA laboratory (optional)
Run the identical callable-site rule on ordinary CPU and a compatible NVIDIA GPU. Start with selftest, then benchmark 64, 128, 256 and 512 synthetic sequences of 16,569 bases. Verify integer counts; record hardware, driver, Python and library versions. Repeat timing at least five times and report median and range. Keep end-to-end transfer-inclusive times distinct from kernel-only timing. A CUDA simulator tests logic, not speed. No physical GPU is required for the science. Check the M4000's Maxwell architecture compatibility before choosing an environment.

## Full investigation (research extension)
Read Fotiadou et al. 2026, DOI 10.1073/pnas.2520565123 and subsequent Nature study DOI 10.1038/s41586-026-10625-1. Acquire the published coding-region alignment and individual/site/date metadata if available. Reconcile specimen IDs, uncertainty, repeated individuals and the original mask (15,350 positions reported). Before examining results, define the age-bin rules, site-balanced resampling, missing-data exclusions and planned contrasts. Compare older and younger diversity, test alternative masks and geographic sampling; then incorporate the additional divergent lineages. Do not interpret a convenience panel, synthetic model or single maternal locus as a population census.

## Publication checklist
Question, sources, physical mechanism, predictions, software versions, input hashes, exact commands, outputs, uncertainty, alternatives, and limitations. Distinguish independently reproduced results from literature claims. Credit original authors and archives. Report inconclusive or contradictory findings. No claim of a dated bottleneck until the full analysis is done.
