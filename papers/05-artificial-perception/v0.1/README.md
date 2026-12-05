# Artificial Perception v0.1 (Paper 05)

Research prospectus plus reproducible CPU demonstration. This is a working, unreviewed paper; no novel biological mechanism is claimed.

- [Manuscript](manuscript.md)
- [Candidate registration and gates](PROTOCOL.md)
- [Reproduction code](reproduce.cjs)
- [Results](results.json)
- [Mitochondrial reference](NC_012920.1.fa)

Reproduce with Node.js (no package installation): `node reproduce.cjs > reproduced.json`. Compare with committed results.json. The test uses deterministic seeded shuffles. The raw source is pinned in the manuscript. Earlier seven-protein pilot results are separately documented, not reproduced by this script.

Atlas publication: https://randosy.github.io/project-atlas/atlas/circuits-to-genomes/artificial-perception/

No external data service, foundation model, GPU or physical measurement is needed for this reproduction. COD, QM9 and larger genomic analyses are planned, not completed.
