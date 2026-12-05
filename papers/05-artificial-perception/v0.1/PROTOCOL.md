# Candidate registration template and release gates

## Before discovery
Record source accession/version and retrieval date; measured/calculated/simulated status; units; inclusion and exclusions; permitted read-only models; data hash; independent discovery and validation partition hashes; primary statistic; baseline models; null models; power plan. Pretrained model overlap must be recorded or unknown explicitly.

## Candidate record
- ID, timestamp, model and version, seed, input hashes
- Exact relation in native units or dimensionless form; domain and intended scope
- Why it is surprising relative to named baseline
- Predicted independently measured outcome and effect threshold
- Falsifier, alternatives, nuisance variables and physical reference class
- Prior-art search and possible rediscovery
- Frozen split and multiplicity adjustment
- Result (pending / failed / supported in scope / independently replicated), uncertainty, interpretation limits

## Gates
G0 — reproduce toy calibration and data provenance.
G1 — blind known-answer recovery across independent historical computer emulators.
G2 — accession-versioned physical/geometric and biological reference sets; experimentally measured vs calculated separately; stratify bond type, geometry, density, chain length, phylogeny and assay.
G3 — preregistered held-out biological predictions against strongest conventional baseline.
G4 — independently replicate and assess novelty. Publish negative candidates.

No model may inspect held-out labels during candidate selection or publish an accepted scientific claim without human review. No autonomous unsupervised retraining or experiment is reported here.

## Data sources
NC_012920.1: archived Atlas input pinned in manuscript. NIST CCCBDB: manually transcribed experimental rCH entries, 17 rows selected by available table excerpt. COD and QM9 are prospective, not ingested. Ideal, jittered and uniform 3D points are simulated.
