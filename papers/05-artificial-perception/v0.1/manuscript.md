# Artificial Perception: Engineering computational instruments for discovery of biological organization

**Randall S. Young, Ed.S.** · ORCID 0009-0003-1657-0243  
Project Atlas / Circuits to Genomes · Paper 05 · v0.1 · 5 December 2026  
Research prospectus and preliminary computational report. Not peer reviewed.

## Abstract

Scientific instruments extend observation; computational instruments can also extend the representations through which observations are organized. We propose an instrument that generates testable candidate relationships rather than merely evaluating hypotheses formulated by its investigator. The PDP-8 motivates a distinction between implementation and behavior, not a claim of a universal biological instruction set. We calibrate the method on paired synthetic digital functions and investigate the spacing of nucleotide occurrences in a real human mitochondrial reference. We extend the comparison space to experimental molecular bond lengths and physical-model point distributions. Synthetic behavior recovery succeeded on 16/16 directed matches; the genomic spacing statistic was 0.0504, against composition-preserving global and local-block permutations. A physical comparison shows that regularity is not unique to inherited biological information. These demonstrations establish a workflow, not a newly discovered biological law. We propose prospective multi-view discovery with independent validation, explicit uncertainty and falsification.

## 1. Intellectual departure

Paper 1 (Architectural Economy) asks how functionality scales and persists; Paper 2 (Functional Continuity) examines specified biological functions; Paper 3 (The Augmented Investigator) examines human–AI inquiry; Paper 4 (The Architectural Bootstrap) addresses initialization and emergence. Here the research object is the discovery instrument. The previous primate-enhancer FEM remains a companion study. The investigator supplies a question, measurement access and standards of evidence, but does not prescribe the relationships to be discovered.

A successful instrument must propose a measurable relationship not supplied as its target, then survive an independent test. Kant motivates the question of perceptual constraints, but neither Kant nor the PDP-8 proves access to reality unmediated. All representations have filters. Biological systems evolve without a fixed, externally specified ISA. The analogy motivates a method, not a biological conclusion.

## 2. Prior work and the novelty boundary

Developmental system drift already describes phenotype conservation despite changes in genetic mechanisms. Protein language models already recover biological features from sequences; Evo 2 extends sequence modeling across domains of life. Therefore conserved function, unsupervised representations and algorithmic hypothesis generation are not themselves new. The proposed contribution is a falsifiable multi-view discovery framework with nonbiological physical reference classes, prospective candidate registration, independent evaluation, and a published rejection ledger. Novelty and performance are hypotheses to establish, not claims of priority.

## 3. Instrument architecture

**Capture:** Freeze accession versions, taxonomy, experimental units, measurement conditions, licenses, data hashes, and model training-overlap metadata. Start with public reference sequences, measured protein functions and experimentally determined structures. Include nonbiological reference datasets as a first-class arm: small-molecule interatomic distances, bond-angle distributions, crystal lattices, disordered materials, spectral spacings, physical time series and simulation ensembles. Record which values are measured, calculated, or simulated.

**Analyze:** Construct independent representations: sequence alignment and k-mer baselines, sequence-model embeddings, geometry and distance graphs, network statistics, and biochemical assay context. Fit on discovery partitions only. Find stable cross-view neighborhoods, discrepancies, and transferable candidate rules. Use dimensionless ratios, quantiles, empirical CDFs, relative dispersion, correlation functions and topology where appropriate; preserve native units and geometry. A base-position gap is not an atomic distance. Do not pool unlike physical observables or infer functional equivalence from equal histogram shapes. Compare within coherent measurement families, and only then compare normalized descriptors.

**Hypothesize:** The agent registers an exact candidate rule, discovery inputs, predicted measurable outcome, competing explanations, prior-art search, uncertainty, and falsifier. Freeze candidates and multiplicity procedures before seeing held-out outcomes. The agent cannot accept its own findings or rewrite the validation split.

**Validate:** Hold out evolutionary lineages, homology groups, assay batches and structures, not random nearly identical sequences. Use sequence-only, composition-preserving, block-shuffled, physical and label-permuted controls. Report effect sizes and uncertainty on independent units, account for training overlap, and commission independent replication. Label functional inference separately from annotation recovery.

**Publish:** Maintain the capture–analyze–publish loop, including failed candidates, raw identifiers, code, seeds, and interpretation limits.

## 4. Calibration A: earlier seven-protein pilot

The prior CPU script was rerun in the working environment: seven manually transcribed reviewed UniProt sequences (P69905, P68871, P02144, P99999, P00044, P68431, P01308); accession sequences not reverified here. Global BLOSUM62 alignment recovered 5/5 eligible nearest-family associations; composition and adjacent-pair representations each recovered 4/5. Across 1,000 sequence-order shuffles, mean hits were 3.553/5 and 503/1,000 reached at least the observed adjacent-pair score. Myoglobin's unexpected proximity to yeast cytochrome c could reflect shared heme-associated properties or composition; it is not a new biological mechanism. The selected panel is tiny and nonrandom; this earlier experiment did not establish model superiority. Its original script is not part of this particular reproduction package.

## 5. Calibration B: behavioral equivalence

Eight four-bit functions have two implementations: native arithmetic/logic and explicit bit-serial logic. This is not historical PDP-8 hardware or emulator data. The algorithm receives 64 aligned input-output observations per anonymized model. It matches unique nearest neighbors by disagreement, abstains on ties, and tests the remaining 192 inputs. Labels are used only to score recovery.

| Outcome | Result |
|---|---:|
| Correct directed matches | 16/16 |
| Exact held-out matches | 16/16 |
| Directed held-out output comparisons | 3072 |
| Output-histogram baseline matches | 10/16 |
| Mean shuffled-input matches (200 trials) | 4.0050/16 |
| Maximum shuffled matches | 8/16 |
| Conditional Monte Carlo tail estimate | 0.0050 |

The recovery of a planted invariant demonstrates the usefulness of aligned relational observations. It does not demonstrate concept invention or transfer to biology. The comparisons are dependent. The stronger historical calibration is a prospective test on independent PDP-8 implementations, variable observation protocols, stateful traces, address relabeling, non-equivalent controls, and a withheld historical ISA specification.

## 6. Calibration C: mitochondrial nucleotide spacing

Use the archived human mitochondrial reference NC_012920.1 (16,569 positions, 1 non-ACGT positions). This is a single reference, not a population. Count consecutive occurrences of each base in linear ACGT runs; do not bridge ambiguous sites or wrap the mitochondrial origin. For an independent Bernoulli event with base proportion p, the geometric-gap coefficient of variation (CV) is sqrt(1-p). Compute the sum of squared deviations of the four observed gap CVs from that approximation. Test this exploratory statistic against 200 whole-sequence composition-preserving shuffles with ambiguous positions fixed, and 200 shuffles of complete 128-position ACGT blocks (ambiguous blocks and trailing partial block fixed).

| Base | Occurrences | Gap count | Observed CV | IID geometric CV |
|---|---:|---:|---:|---:|
| A | 5124 | 5122 | 0.8243 | 0.8311 |
| C | 5181 | 5179 | 0.9108 | 0.8290 |
| G | 2169 | 2167 | 1.1405 | 0.9322 |
| T | 4094 | 4092 | 0.8854 | 0.8677 |

Observed statistic: 0.0504. Global shuffle mean: 0.0007; 0/200 equal or exceed observed, corrected Monte Carlo tail 0.0050. Block shuffle mean: 0.0420; 0/200 equal or exceed observed, corrected tail 0.0050. These nulls answer different questions. Shuffling whole sequence removes local order; shuffling blocks retains most local order. The statistic and block size were chosen for this exploratory demonstration; no population-level inference, genome-wide multiple-testing claim, or new function follows. Local composition, coding structure, strand asymmetry, repeat content and mutation are possible explanations. A preregistered study across independent taxa and genomic compartments is required.

## 7. Physical reference arm: order outside genetic information

A regular crystal can express striking order without DNA, selection or software. Conversely, disordered matter may show structured distributions. We compare three modeled 3D point processes with 125 points: a 5 x 5 x 5 simple cubic lattice (unit spacing), 100 independently jittered cubic configurations (each coordinate receives uniform displacement in [-0.15,0.15]), and 100 uniformly distributed point clouds in the same finite cube. Compute each point's nearest-neighbor distance, then its CV. No periodic boundary conditions; these are synthetic models, not experimentally measured crystals.

For measured molecular comparison, manually transcribe 17 experimental C–H bond-distance entries from the available excerpt of NIST CCCBDB's bond-length comparison table. It is a convenience sample, ordered by model error, with repeated species and chemically diverse bond contexts; no population inference. The chemical distances retain ångström units. The dimensionless CV is descriptive only.

| Reference | CV |
|---|---:|
| Ideal simple cubic model | 0.0000 |
| Jittered cubic model, mean of 100 | 0.0808 |
| Uniform cube model, mean of 100 | 0.3879 |
| NIST experimental C–H convenience sample, n=17 | 0.0069 |

The bond sample mean is 1.0872 Å, range 1.063–1.1 Å. Biological sequence gaps, atomic bond lengths, and nearest-neighbor geometry are different observables. A common statistic is useful for calibrating what an instrument detects, not for claiming shared mechanisms or ranking life by order. Next: compare independently sampled experimental COD CIF structures, QM9 calculated molecular geometries, and experimentally characterized biological structures, stratified by geometry, density, element and measurement method; use physically meaningful nulls and distance graphs, not only histograms.

## 8. Prospective research program

Stage I: accession-versioned panel of ~10,000 reviewed natural proteins and independent measured functions, with matched decoys; public sequence data and measured nonbiological references. Benchmark simple alignment and composition before embeddings. Use homology-aware, lineage-held-out validation. Stage II: build complementary protein, structure, network and genomic representations (e.g., Evo 2 embeddings); fit only on discovery sets, record overlap with pretrained models. Stage III: rank stable cross-view candidate relationships and register them before testing. For each, require an independent measured functional prediction beyond the best conventional baseline, robust negative controls and multiplicity adjustment, external replication and prior-art review. Stage IV: autonomous bounded cycles of discovery and falsification, with independent human scientific judgment. Scale from CPU to GPU where justified; no full-data ingestion or foundation-model execution is claimed.

The highest-value experiment is a blinded cross-view comparison of low-sequence-similarity natural proteins with independent measured biochemical roles. Evaluate whether the learned representation predicts held-out function beyond alignment, composition, size, phylogeny and structure-only baselines. Register primary metric, effect threshold, and power analysis before accessing labels. Report failures, not just the most interesting selected candidates.

## 9. Limitations and contribution

This is a research prospectus with two new CPU-only calibrations plus a rerun of a small earlier protein pilot. The observed genomic statistic is exploratory, the digital calibration deliberately planted, the physical lattices simulated, and the bond sample selected for convenience. Neither biological functional fluency nor an unknown biological architecture has yet been established. The goal is ambitious: to turn AI from an answer-generating tool into an accountable instrument capable of discovering and testing relationships we have not initially imagined. The evidence, not the ambition, determines the claim.

The research question and cross-domain reference direction originate with the human investigator; AI assisted with methodology, implementation, calculation, drafting and publication. No independent specialist review or peer review has been completed. Author review of this working draft remains appropriate.

## References and data

- Kant, I. (1781/1787). *Critique of Pure Reason*.
- True, J. R. & Haag, E. S. (2001). Developmental system drift and flexibility in evolutionary trajectories. *Evolution & Development*, 3, 109–119. https://doi.org/10.1046/j.1525-142x.2001.003002109.x
- Lin et al. (2023). Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science*. https://doi.org/10.1126/science.ade2574
- Genome modelling and design across all domains of life with Evo 2 (2026). *Nature*, 652, 1349–1361. https://doi.org/10.1038/s41586-026-10176-5
- NCBI RefSeq NC_012920.1. https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1 ; archived input https://github.com/RandoSY/project-atlas/blob/47d04487a1d25e6d9b8c6b3dc52537e9acdc2fa5/web/atlas/biological-time-machine/data/raw.fa (blob f38272a4e9ed069393aa8d563e2467dfa08bf432).
- NIST CCCBDB, release 22, experimental column of bond-length table. https://cccbdb.nist.gov/bondlengthmodel2x.asp?basis=1&method=2
- Crystallography Open Database, prospective experimental structures. https://www.crystallography.net/cod/
- Ramakrishnan et al. (2014). Quantum chemistry structures and properties of 134 kilo molecules. *Scientific Data*, 1, 140022. https://doi.org/10.1038/sdata.2014.22 (QM9; computed rather than measured).
- UniProt reviewed protein entries: https://www.uniprot.org/ .
