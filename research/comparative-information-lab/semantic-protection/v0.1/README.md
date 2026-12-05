# Comparative Information Laboratory — semantic protection v0.1

5 December 2026 · Exploratory educational replication · supports monograph Chapter 4 (Paper 6).

## Question
Does the standard genetic code limit the chemical severity of a one-base substitution, even when the amino acid changes? Established prior art, not a novel hypothesis. Distinguish exact meaning preservation (synonymy) from lower change in a physicochemical proxy (hydropathy). Neither is error detection or repair.

## Data and method
NCBI translation tables 1 and 2 (https://www.ncbi.nlm.nih.gov/datasets/docs/v2/data-processing/taxonomy-processing/genetic-codes/), ordinary internal codon meanings, not alternative initiation or context-dependent termination. Kyte–Doolittle hydropathy values from https://web.expasy.org/protscale/pscale/Hydropath.Doolittle.html (J Mol Biol 157:105–132, 1982). Enumerate directed single-base substitutions from each sense codon, equal weight. Count synonymy, amino acid changes and stop destinations separately. Primary statistic: mean squared hydropathy difference on nonsynonymous sense-to-sense edges. Exclude stops from this statistic rather than assign arbitrary chemical penalties. Two Monte Carlo controls preserve codon-class geometry and stop locations: (1) shuffle the 20 amino acid labels across existing synonymous classes; (2) shuffle only labels with equal class size, preserving each amino acid's codon multiplicity. 10,000 random draws per control per code, deterministic seed 20261205, one-sided empirical lower tail (1 + count at or below observed)/(10001). Absolute differences and mitochondrial table are exploratory sensitivity checks. The analysis was specified before computing in this session, not formally preregistered; no multiplicity-adjusted confirmatory inference. Randomized assignments are mathematical controls, not alternative biological designs.

## Results
| Code | Same amino acid | Different amino acid | Stop | Total |
|---|---:|---:|---:|---:|
| Standard | 134 | 392 | 23 | 549 |
| Vertebrate mitochondrial | 128 | 380 | 32 | 540 |

| Code / control | Observed squared hydropathy difference | Null mean | Empirical lower tail |
|---|---:|---:|---:|
| standard / all_class_labels | 12.6052 | 17.8801 | 0.006899 |
| standard / equal_degeneracy_only | 12.6052 | 18.6293 | 0.000100 |
| vertebrate_mitochondrial / all_class_labels | 11.7744 | 17.8706 | 0.001200 |
| vertebrate_mitochondrial / equal_degeneracy_only | 11.7744 | 17.8011 | 0.000800 |

See results.json for exact values, per-position counts, absolute-difference sensitivity, and null quantiles. All computations were executed in JavaScript; standalone Node wrapper is generated from the executed function, not independently rerun. Hydropathy is one property, not fitness, clinical risk, enzyme activity or actual mutation rates. Uniform edge weighting ignores codon usage, sequence context, mutation biases and tRNA biology. The two tables share evolutionary history; they are not independent biological replicates. Null distributions are conditional on chosen class partitions and are not evolutionary probability distributions. No claim of optimality or causal evolutionary explanation. The recent gene-level study controls for codon usage and goes beyond this table-level calibration; no essential-gene replication is claimed.

## Prior art
- Haig & Hurst (1991), A quantitative measure of error minimization in the genetic code, https://pubmed.ncbi.nlm.nih.gov/1960738/
- Freeland & Hurst (1998), The genetic code is one in a million, https://pubmed.ncbi.nlm.nih.gov/9732450/
- Koonin & Novozhilov (2009), Origin and evolution of the genetic code: the universal enigma, https://pmc.ncbi.nlm.nih.gov/articles/PMC3293468/
- Conde et al. (2026), Essential genes are enriched in semantic error-protected coding sequences, https://doi.org/10.1016/j.biosystems.2026.105991

Reproduce: Node.js 18+ `node semantic.cjs > replay.json`; compare against results.json. Human-directed research question, AI-assisted computation and drafting. No new wet-lab work.