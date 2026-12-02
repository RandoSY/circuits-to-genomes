# The Architectural Bootstrap
## Investigating the emergence of functional organization before genetic encoding
Randall S. Young, Ed.S. · ORCID 0009-0003-1657-0243 · 2 December 2026
Version 0.1 — working manuscript, not peer reviewed.

### Abstract
We investigate the conditions under which non-genetic chemical networks could establish, maintain and transmit functional organization. We distinguish structural autocatalytic closure, initialization, kinetic persistence, inheritance and cumulative evolution. An exploratory binary-polymer CPU simulation sampled 4,800 networks. At 62 species and mean catalytic degree 4, 170/200 networks contained a reflexively autocatalytic food-generated set (RAF), versus 15/200 with any constructively accessible catalyzed reaction. Neither measure demonstrates full chemical startup. We propose independent graph validation, kinetic models, compartmental inheritance and CUDA parameter sweeps. No claim of historical abiogenesis or missing genomic information is made.

### 1. Research question and scope
Can elementary chemical functions compose into persistent, self-regenerating organizations, and under what conditions can these organizations transmit functional state and accumulate novel capabilities without template-directed nucleic acid replication? Paper 1 addresses architectural economy and scaling; this paper addresses the logically prior problem of architectural origin. The compact raw representation of a genome relative to the description of an organism motivates the question, but these are not comparable information measures. No deficit has been established.

NAND-to-latch illustrates the emergence of state through connectivity. PDP-8 experiments demonstrate instruction reuse and distributed costs. A BIOS initializes pre-existing computer hardware. In contrast, a chemical bootstrap must assemble and regenerate its architecture from interactions and available energy and materials. The analogy is heuristic, not a molecular mechanism or evidence of design. Pre-genomic here means without template-directed nucleic acid replication, not an established historical epoch. RNA-first, metabolism-first and coevolution remain alternatives.

### 2. Background
RAF and constructively autocatalytic sets are established prior art [1,2]. Chemical bistability [3], abiotic metabolic intermediates [4] and lipid assemblies [5] motivate distinct stages. Structural closure does not ensure kinetic persistence; persistence does not ensure heritable variation; inheritance does not ensure open-ended evolution. The adverse analysis of compositional evolvability [6] must be treated as a central benchmark rather than ignored. The novelty of any future contribution must be assessed against these precedents.

### 3. Operational definitions
Let X be molecular types, R directed reactions, C catalyst assignments, and F externally available food. A food-generated reaction subset can be reached from F using its reactions without imposing catalyst order. A RAF is nonempty, food-generated and each reaction has a catalyst in its food closure. Strict food-only catalytic closure adds a reaction's products only if reactants and at least one catalyst are already accessible. This qualitative algorithm ignores stoichiometric multiplicity, rate, concentration and energetic constraints. A nonempty strict subset is not full RAF startup. The five gates are structural closure; initialization; persistence under turnover; state inheritance; cumulative adaptation.

### 4. Hypotheses and falsification
B1: under specified random-network ensembles, structural closure can become prevalent before strict food-only catalytic accessibility. Confirm on independent seeds and model families; quantify the accessible fraction of each maximal RAF and compare against analytic nulls and independent implementations.
B2: selected feedback networks sustain distinct states under common inputs longer than matched feedback-disrupted controls. Null: no meaningful retention advantage.
B3: under specified compartment division models, chemical states are transmitted above shuffled-parent and common-environment controls. Null: parent identity has no predictive value conditional on environment.
B4: under matched resources, heritable variation supports sustained gains in validated functional performance compared with nonheritable controls. Null: gains vanish under independent tests or saturate before prespecified thresholds.
B1 has exploratory support only; B2–B4 remain prospective. Define endpoints, effect sizes, replication, uncertainty and decision thresholds before confirmatory analysis. Report negative results and avoid moving thresholds.

### 5. Exploratory CPU pilot
Binary polymers of lengths 1–n (n=3,4,5) give 14,30,62 species. Food is the two one-character polymers. Each ordered split supplies a directed ligation and cleavage. Independent catalyst assignments use p=f/R, f the expected reactions catalyzed per species and R the reaction count. Seed 20261202; 200 networks per condition; eight densities, three sizes. Four small assertion tests and a C++ CPU comparison on the 4,800 cases support implementation consistency, not independent validation. CUDA source exists but has not been compiled or executed on hardware.

At n=5, observed percentages:
| f | RAF present | Nonempty strict subset |
|---:|---:|---:|
|0|0|0|
|0.25|0.5|0|
|0.5|1.5|0.5|
|1|2|1.5|
|2|9.5|3.5|
|4|85|7.5|
|8|99.5|12.5|
|16|100|26.5|

These are descriptive results from a toy ensemble, not chemical measurements. The difference depends on the imposed catalyst-assignment distribution and restrictive startup rule. No measured GPU speedup, historical inference or evidence of chemical inheritance is claimed.

### 6. Prospective experimental program
A. Reproduce graph classifications with published RAF software; compare CAF size to maxRAF size and compute seed requirements. Sweep size, food composition, catalyst degree, correlated assignments and alternate reaction families. Retain per-network results and binomial intervals.
B. Introduce explicit stoichiometry, reversible reactions where appropriate, fuel, background uncatalyzed rates, dilution and degradation. Check mass balance and thermodynamic plausibility. Compare food-only, seeded, feedback-disrupted and matched random networks; measure startup time, sustained flux and recovery.
C. Add compartments, growth, stochastic partitioning and division. Distinguish environmental recurrence from inherited state by transferring descendants into common conditions. Measure conditional parent-offspring association and persistence over multiple generations.
D. Compare template-free and template-assisted systems under matched budgets; measure held-out functionality, response to selection, extinction and loss of variation.
E. Audit an existing minimal-cell model for genome-derived, independently measured, fitted, assumed and physical inputs. This addresses information provenance, not the origin of life.

### 7. CUDA strategy
Parallelize independent network realizations; exact CPU/GPU classification equivalence precedes performance claims. The initial uint64 representation supports up to 64 species; larger ensembles require multiword bitsets or alternative sparse representations. Measure wall-clock including transfer and separately kernel time, report hardware/software versions and seeds. For kinetics, use parallel independent trajectories or parameter sets after numerical verification. No GPU result is reported until measured.

### 8. Limitations and conclusion
A RAF is a mathematical property, not a living organism. Random model catalysts are assigned rather than chemically derived. The graph omits energetics, stoichiometry, concentrations, kinetics and compartments. The historical order of biological innovation remains unknown. The useful contribution is a research program that separates architectural existence from self-establishment, persistence, inheritance and evolvability. A failure to bridge any gate is scientifically informative.

### References and evidence register
1. Hordijk and Steel. Detecting autocatalytic, self-sustaining sets in chemical reaction systems (2004). https://pubmed.ncbi.nlm.nih.gov/15038982/
2. RAF theory background. https://pmc.ncbi.nlm.nih.gov/articles/PMC4428007/ ; CatReNet https://doi.org/10.1093/bioinformatics/btae515
3. Memory, switches, and an OR-port through bistability in chemically fueled crystals (2022). https://doi.org/10.1038/s41467-022-30424-2
4. Iron-promoted reactions for metabolic intermediates (2019). https://doi.org/10.1038/s41586-019-1151-1
5. Lipid compositional inheritance research. https://pmc.ncbi.nlm.nih.gov/articles/PMC6073634/
6. Vasas et al. Lack of evolvability in self-sustaining autocatalytic networks (2010). https://doi.org/10.1073/pnas.0912628107
7. Paper 1 v14 pre-genomic evidence map: ../../01-architectural-economy/source-v14-scaling-draft/PRE_GENOMIC_BOOTSTRAP.md
8. PDP-8 companion: ../../../research/pdp8-information-lab/v0.1/README.md

### Disclosure
Human-directed AI-assisted development. Independent specialist review, primary reference verification and independent computational validation remain required. No authorship attribution to AI; no claim of peer review. Preserve negative outcomes, immutable versions and exact software provenance.
