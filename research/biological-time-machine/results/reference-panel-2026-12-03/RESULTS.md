# First authentic reference-panel result — 3 December 2026

**Executed successfully:** [GitHub Actions run 47155056215](https://github.com/RandoSY/circuits-to-genomes/actions/runs/47155056215), source commit 53453693ce4c591226d8d15c634cfe10aa6942bb. Eight versioned public mitochondrial genomes, MAFFT alignment of 16,578 columns, 28 unique pairs, zero below the 80% callable-site threshold, unrooted neighbor-joining tree generated. Full CPU and CUDA simulator self-tests passed; no physical GPU benchmark.

| Pair grouping | Pairs | Mean callable-site mismatch (%) | Range (%) |
|---|---:|---:|---:|
| Within Neanderthals | 15 | 0.123153 | 0–0.277711 |
| Neanderthal / modern human | 6 | 1.223549 | 1.207438–1.243661 |
| Denisovan / Neanderthal | 6 | 2.266369 | 2.234165–2.288509 |
| Denisovan / modern human | 1 | 2.324458 | 2.324458 |

This descriptive panel has much lower average mitochondrial distance among its six Neanderthal records than between Neanderthal and modern-human records; the Denisovan reference is more distant from both groups. This is consistent with the published maternal-lineage relationship, not a nuclear-genome result, not a demonstration of ancient demography, and not independent replication of the 2026 bottleneck conclusion. The zero-distance pair deserves inspection: identical callable sites do not establish individual identity. Pair-specific masks and shared individuals complicate inference. CPU distance-stage time on the hosted runner was 0.000687421 s; not a full pipeline or GPU performance measure.

Alignment SHA-256: e64a72a67a9b907e0e240103a7fde85faea9f15bba7d7587197c36fea211c014.

[Run artifact (nine files, expires 3 March 2027)](https://github.com/RandoSY/circuits-to-genomes/actions/runs/47155056215/artifacts/15749818586). Contains FASTA, manifest, CSV, Newick, JSON, version and checksums. Artifact ZIP SHA-256 f99d6c7177f646962791abc35f8a814f815762e712f2970a69e1f4fd668d9a7b. Permanent preservation of these raw outputs is required; this report preserves the logged numerical summary.

Sources: https://doi.org/10.1093/gbe/evx114 (reference panel provenance); https://doi.org/10.1073/pnas.2520565123 (inspiration for full follow-on investigation).
