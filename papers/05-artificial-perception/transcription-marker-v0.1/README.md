# Startup and initialization markers — exploratory audit v0.1

Paper 05 companion · December 5, 2026

## Research question
Can machine observation recover recurring control markers without being supplied their meaning? Distinguish marker identity, position, relation, and functional evidence. Computer startup files supply a known-answer comparison: systemd distinguishes ordering (After, Before), requirements (Requires, Wants), and execution (ExecStart). Biological counterparts are distributed regulatory elements, not literal files. Start codons belong to translation, not transcription initiation. Transcription start sites, promoter recognition, and regulatory context must be distinguished.

## Completed read-only audit
Two published E. coli reporter sequence collections are used as a convenience calibration. Exact duplicates removed; invalid sequence strings excluded. Seeded sequence-only 80/20 split. Scan all six-base words; count presence per sequence, rank by prevalence difference versus a single composition-preserving shuffle per sequence. No activity values or known motif labels enter the ranking. Examine persistence in held-out sequences against independently shuffled copies. This is an exploratory descriptive control, not an inferential test or functional characterization. Designed library components and flanking sequences may dominate, and random splitting does not isolate regulatory families. No optimization, sequence synthesis, or promoter strength prediction is conducted.

### urtecho3c
10898 original rows; 9410 unique ACGT sequences; 7528 discovery and 1882 holdout.

| Rank | Discovery prevalence | Shuffled prevalence | Holdout prevalence | Holdout shuffled prevalence |
|---|---:|---:|---:|---:|
| 1 | 0.7116 | 0.0434 | 0.7056 | 0.0436 |
| 2 | 0.6718 | 0.0414 | 0.6759 | 0.0510 |
| 3 | 0.6460 | 0.0270 | 0.6440 | 0.0340 |
| 4 | 0.6460 | 0.0275 | 0.6440 | 0.0266 |
| 5 | 0.6623 | 0.0464 | 0.6637 | 0.0499 |
| 6 | 0.6460 | 0.0310 | 0.6440 | 0.0351 |
| 7 | 0.6460 | 0.0324 | 0.6440 | 0.0298 |
| 8 | 0.6460 | 0.0375 | 0.6440 | 0.0393 |
| 9 | 0.6460 | 0.0422 | 0.6440 | 0.0303 |
| 10 | 0.6460 | 0.0462 | 0.6435 | 0.0356 |

### hossain3d
4350 original rows; 4350 unique ACGT sequences; 3480 discovery and 870 holdout.

| Rank | Discovery prevalence | Shuffled prevalence | Holdout prevalence | Holdout shuffled prevalence |
|---|---:|---:|---:|---:|
| 1 | 0.4141 | 0.0198 | 0.4080 | 0.0184 |
| 2 | 0.3701 | 0.0190 | 0.3586 | 0.0184 |
| 3 | 0.2443 | 0.0198 | 0.2448 | 0.0115 |
| 4 | 0.2434 | 0.0224 | 0.2540 | 0.0264 |
| 5 | 0.2339 | 0.0187 | 0.2414 | 0.0264 |
| 6 | 0.2330 | 0.0190 | 0.2310 | 0.0230 |
| 7 | 0.1221 | 0.0172 | 0.1287 | 0.0172 |
| 8 | 0.1264 | 0.0218 | 0.1149 | 0.0195 |
| 9 | 0.1161 | 0.0144 | 0.1218 | 0.0172 |
| 10 | 0.1158 | 0.0158 | 0.1253 | 0.0218 |

## Next steps
Use experimentally mapped natural transcription start sites and matched genomic negatives. Recover position distributions relative to independently supplied start coordinates, distinguish recurring markers from fixed assay scaffolds, evaluate positional/dependency relationships, and test candidate roles against independent annotations and measured activity. Use real startup files and traces as a separate known-answer control. Preserve distinctions among ordering, requirement, activation, and conditional context. Test transfer across regulatory families and species, not random variants alone. No claim of novel biological function.

## Reproduce
Node.js 18+; download pinned input CSVs and run `node marker-audit.cjs urtecho3c.csv hossain3d.csv`. Full input provenance:
- https://raw.githubusercontent.com/LucasCoppens/PromoterAtlas_paper/f54962e82690a311c271c623c12cd22ffdd6a0a6/data/lafleur2022/processed/urtecho3c.csv (blob a0f0a51439df5cfd757b7cf39a869ecc6b3f0d14)
- https://raw.githubusercontent.com/LucasCoppens/PromoterAtlas_paper/f54962e82690a311c271c623c12cd22ffdd6a0a6/data/lafleur2022/processed/hossain3d.csv (blob 4b50a42e27322bcc57b66a3c8a65b0102dd66e67)
- LaFleur et al. 2022, Nature Communications 13, 5159, https://doi.org/10.1038/s41467-022-32829-5
- https://doi.org/10.1093/nar/gkl956 (known promoter architecture; independent background)
- https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html (startup configuration semantics)

Earlier proposed activity clustering and synthetic startup trace calibration are not reported as completed here. AI-assisted exploratory analysis; human review pending.
