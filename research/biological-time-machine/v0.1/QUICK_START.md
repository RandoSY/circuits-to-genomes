# DNA: The Biological Time Machine — Plain-English Quick Start

*Web reading companion adapted from the supplied four-page Project Atlas field guide, 3 December 2026. Original PDF remains unchanged; this is not a byte-for-byte copy.*

[Open the interactive exhibit](https://randosy.github.io/project-atlas/atlas/biological-time-machine/) · [Read the illustrated web guide](https://randosy.github.io/project-atlas/atlas/biological-time-machine/quick-start.html)

## The honest promise
Practice examples are synthetic. The eight-genome scoreboard uses authentic archived ancient and modern mitochondrial genomes. Full demographic replication of the 59-sequence study and physical GPU timing remain open.

## 1. From ground to screen
The story begins with a tooth, not a computer. Mitochondrial DNA (mtDNA) is a small circular genome located in the mitochondrial matrix, outside the nucleus. Many cells contain numerous copies. After death, chemical damage and microbes break DNA into fragments; dense bone or teeth can preserve some. Researchers micro-CT scan and sample fossils, extract and enrich DNA in a clean laboratory, check contamination and characteristic damage, align reads and write N at unresolved positions. The 2026 team sampled 8–77 mg of powder. Archaeological context and dates matter; a maternal tree is not a photograph of history.

## 2. The Ice Age detective mystery
Fotiadou and colleagues reported 10 new and 49 earlier Neanderthal mitochondrial sequences and investigated a proposed glacial refugium and later expansion. Later research complicates the lineage picture. Our starter panel contains one modern human reference, six Neanderthals (two Vindija, two Feldhofer, El Sidrón and Mezmaiskaya) and one Denisovan.

## 3. Warm up
Use the fragment slider to recover the synthetic 12-letter sequence ACGTACGTACGT. The first fragment resolves six sites, the second nine and the third twelve. Later conflicting reads can create ties. Never invent missing letters.

## 4. Our first authentic result
Eight genomes, 16,578 alignment columns, 28 pairs:
| Comparison | Mean mismatch |
|---|---:|
| Neanderthal / Neanderthal | 0.123% |
| Neanderthal / modern human | 1.224% |
| Denisovan / Neanderthal | 2.266% |
| Denisovan / modern human | 2.324% |

These describe maternal sequence relationships, not dated population collapse.

## 5. Think like a skeptical scientist
Common-site within-Neanderthal distance is 0.120%; restricting to the broad non-control region gives 0.086%. Leaving out Mezmaiskaya 1 lowers the common-site result to 0.047% (about 61%). Vindija 33.25 and Feldhofer 1 show zero mismatches across 16,564 pairwise callable sites; this does not establish individual identity. Human mtDNA contains 37 genes (13 protein-coding, 22 tRNA, 2 rRNA) and regulatory regions. It is usually maternally inherited and reflects mitochondria's bacterial ancestry.

## 6. Six browser stations
1. Observe: load eight real genomes, reset practice or import aligned FASTA.
2. Compare: inspect exact counts and distance matrix; skip ambiguous bases and gaps.
3. Relate: rank pairs and compute a descriptive neighbor-joining tree (v0.2 also supports imported alignments, subject to coverage).
4. Population: simulate founder sampling with eight maternal lineages; a teaching model, not a historical estimate.
5. CUDA: compare CPU and GPU arithmetic. 59 genomes imply about 28.35 million comparisons at 16,569 sites; 512 imply about 2.17 billion. Real GPU timing remains unmeasured.
6. Research: consult papers, data archives and code; explain uncertainty.

## Pocket decoder
**mtDNA:** circular mitochondrial genome. **N:** unresolved or ambiguous base. **Control region:** regulatory region. **Refugium:** region where populations survive adverse climate. **Neighbor joining:** distance-based tree method. **Bottleneck:** sharp population reduction; founder sampling can reduce lineage diversity.

[Full citations and methods](https://randosy.github.io/project-atlas/atlas/biological-time-machine/#references) · [Investigator guide](INVESTIGATOR_GUIDE.md)

Original supplied PDF: `DNA-The-Biological-Time-Machine-Guide.pdf`, four US-letter pages, 253058 bytes; SHA-256 `340a33b55eceb2b312ec7139886814c7b738758308fa09e2c97f527da62f28b3`. The web companion updates the station-3 description to v0.2 and uses qualified biological wording; the original file has not been altered.
