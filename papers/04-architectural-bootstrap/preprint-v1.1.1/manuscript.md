# The Architectural Bootstrap
## Mining digital-design criteria for biological information initialization: a reproducible computational pilot
Randall S. Young, Ed.S. | Independent researcher, Indiana, USA | ORCID: 0009-0003-1657-0243
Circuits to Genomes, Paper 4 | v1.1.1 editorial polish | Working methodological pilot | 2 December 2026 | Not peer reviewed

### Abstract
How can a chemical system acquire functional organization before template-based genetic inheritance? We propose a design-criteria mining method: extract independently testable functional requirements from conventional digital systems, including gates, latches, the PDP-8 and microcontrollers, then translate them into chemically appropriate observables. We distinguish formal catalytic closure from constructive access and persistent state from inheritance. In 700 abstract binary-polymer networks (14 species, 40 directed reaction entries, seven catalysis densities, 100 trials per condition), the fraction containing a maximal reflexively autocatalytic food-generated set (RAF) at density four was 98%, whereas 30% had a nonempty maximal RAF fully constructively accessible. A separate dimensionless Schlögl-type model retained two stable states, 0.1 and 1.0, under identical external conditions; removing quadratic positive feedback yielded a common equilibrium near 0.07334. Separate set-based CPU reproduction and time-step refinement reproduced the archived pilot. The results illustrate established theory and support a staged experimental methodology, not a new origin-of-life mechanism. We propose initialization, persistence, resource and perturbation tests before attempting heredity.

### 1. Introduction and research question
The relatively compact raw representation of the human genome motivates the question of how functional complexity scales, but comparing genome bytes with the descriptive complexity of an organism does not establish missing biological information. The more tractable inquiry begins at elementary function: what organization is needed to initialize a stateful, self-maintaining chemical system? Paper 1 studied economy and functional continuity in engineered and biological systems. This separate Paper 4 investigates origin. The motivating analogy is the path from stateless logic to a powered latch and eventually a programmable machine. Unlike a designed computer, an early chemical system must assemble its own organization under physically realizable conditions. Neither a literal chemical BIOS nor a historical sequence of metabolism before RNA is assumed.

#### 1.1 Start beneath the BIOS
How does something that is not alive acquire the ability to become alive? DNA structure and the subsequent understanding of genetic expression explain important machinery in existing organisms. The question here begins earlier: which physical and chemical capabilities are available before template-based genetic inheritance?

In a deliberately stretched computing analogy, genetic regulation and protein production sit near the operating-system level. Chemical initialization and self-maintenance are closer to firmware; elementary chemical operations and feedback are closer to microcode; bonding and molecular interactions are closer to circuitry. The physical properties of matter underlie all of them. The analogy is a way of selecting questions, not an equivalence or a chronology.

#### 1.2 Nature organizes; circuits combine capabilities
Snowflakes, quartz crystals and self-assembled lipid vesicles show that ordered structures can arise from physical interactions without a genome. The conditions differ, and none is by itself alive. The hypothesis is that matter may also support elementary functional organization under suitable conditions.

A NAND gate carries out an elementary operation. Two appropriately cross-coupled gates can maintain a state while powered. Many such circuits can be organized into a programmable computer. The lesson is not that molecules are digital gates, but that the organization of components can enable capabilities not possessed by any component alone.


*Illustration (nature): see the [expanded PDF](The_Architectural_Bootstrap_v1.1.1.pdf) or extract `figures/nature.png` from the [complete editable source package](Architectural_Bootstrap_v1.1.1_Source.zip).*

*Illustration (logic): see the [expanded PDF](The_Architectural_Bootstrap_v1.1.1.pdf) or extract `figures/logic.png` from the [complete editable source package](Architectural_Bootstrap_v1.1.1_Source.zip).*

#### 1.3 Who makes the first X?
Imagine a reaction producing molecule X. If X accelerates its own production, it is autocatalytic. But the capacity to grow does not guarantee the capacity to start: if no X is present and no basal route produces it, feedback cannot begin. A slow uncatalyzed route or a small supplied seed changes that starting condition.

The illustrative browser model uses dx/dt = (b + c x)(1 - x), with x a dimensionless product fraction, b a basal rate and c a feedback rate. For a basal route b = 0.04, initial x = 0, the ordinary trajectory (c = 0) reaches half conversion at approximately 17.33 time units; feedback (c = 1) reaches it at about 3.17. With no basal route or seed, both remain zero; a supplied seed x = 0.02 permits feedback to grow. This is a teaching model, separate from the 700-network and Schlögl pilots, not a measured chemical rate or a thermodynamically calibrated reaction.


*Illustration (feedback): see the [expanded PDF](The_Architectural_Bootstrap_v1.1.1.pdf) or extract `figures/feedback.png` from the [complete editable source package](Architectural_Bootstrap_v1.1.1_Source.zip).*

*Illustration (teaching_curves): see the [expanded PDF](The_Architectural_Bootstrap_v1.1.1.pdf) or extract `figures/teaching_curves.png` from the [complete editable source package](Architectural_Bootstrap_v1.1.1_Source.zip).*

#### 1.4 Can chemistry remember?
Two valleys provide an analogy for persistent states: a system tends to return toward one of two stable configurations after a small disturbance, and a sufficiently large disturbance can shift it to the other. The paper tests an illustrative deterministic chemical rate law with two stable equilibria under identical maintained conditions. A pulse changes the initial state and can cross the separating unstable equilibrium. Removing the quadratic feedback term leaves one equilibrium. The valley illustration is conceptual, not a measured free-energy landscape. Persistent state is not yet replication or genetic memory.


*Illustration (valleys): see the [expanded PDF](The_Architectural_Bootstrap_v1.1.1.pdf) or extract `figures/valleys.png` from the [complete editable source package](Architectural_Bootstrap_v1.1.1_Source.zip).*

#### 1.5 A progression of testable capabilities
Start: initiate function from available material. Grow: amplify useful products. Remember: retain a state. Survive: recover or persist under disturbance. Reproduce: transmit organized function. Evolve: sustain heritable variation and selection. These are proposed experimental milestones, not an established historical sequence; the current structural, teaching and deterministic models address aspects of the first three separately.

A GPU can potentially explore many parameter combinations in parallel, like a collection of simulated laboratories. The ordinary CPU remains the reference implementation so that anyone can reproduce the pilot. Larger search spaces do not substitute for physical realism, controls or independent validation. The next step is a shared kinetic/stochastic model connecting structural accessibility to persistent function.


*Illustration (gpu): see the [expanded PDF](The_Architectural_Bootstrap_v1.1.1.pdf) or extract `figures/gpu.png` from the [complete editable source package](Architectural_Bootstrap_v1.1.1_Source.zip).*

### 2. Prior work and position
RAF algorithms identify collective catalytic closure and food generation [1]. Mossel and Steel distinguish RAF from constructively autocatalytic food-generated (CAF) sets and analyze random-network thresholds [2]. CatReNet is an existing independent analysis tool [3]. The Schlögl reaction model and its stochastic extensions establish nonequilibrium bistability [4,5]. Laboratory chemical networks exhibit feedback-driven bistability and oscillation [6]; chemically fueled crystals demonstrate memory without autocatalysis [7]. Iron-promoted reactions yield metabolic precursors without modern enzymes [8]. These studies establish candidate capabilities, not their historical sequence. The limits of compositional evolvability [9] constitute essential adverse evidence. RNA-first and coupled pathways remain alternatives. The companion annotated narrative literature review contains 25 entries; it is not a systematic novelty search. The contribution proposed here is a cross-domain measurement procedure and accessible pilot implementation, not priority for RAF, CAF, chemical memory or metabolism-first ideas.

### 3. Method: mine digital design criteria, not digital mechanisms
A digital designer distinguishes a valid circuit from one that starts correctly, maintains state, tolerates disturbance and operates within power and timing limits. Apply the same discipline to chemistry without requiring binary logic, a central processor, clock, instruction set or programmer. For every criterion, specify a system boundary, inputs, observable, matched comparator, and failure condition; label the evidence level. Compare PDP-8 console bootstrap [11], microcontroller power-on and brownout reset [10], latch feedback and state, and system-level observability. Arduino is a board/software ecosystem, not a single processor architecture; some microcontrollers are Harvard rather than von Neumann. Their initialization roles are comparable, not identical.

| Design criterion | Chemical question | Observable / failure test |
| Cold start and bootstrap | Can food alone initiate function? | Reachability; time-to-start; failure without seed |
| Initialization dependencies | Which prerequisites must exist first? | Accessible fraction; required seeds; blocked dependencies |
| Power and resource budget | Can function persist under bounded feed and fuel? | Mass balance, flux, dissipation; starvation or extinction |
| Timing and sequencing | Do events occur in a viable order? | Induction time, rates, competing reactions; missed transition |
| State and feedback | Can identical conditions support distinct persistent states? | Retention, switching, feedback ablation |
| Reset and recovery | Can function re-establish after disturbance? | Recovery probability and time; irreversible collapse |
| Interfaces and isolation | Can functions couple without destructive interference? | Boundary transport, cross-talk, leakage |
| Observability and verification | Can readiness be independently inferred? | Measured output, false readiness, matched controls |
| Replication and transfer | Can organization survive division? | Conditional parent-offspring fidelity; shuffled-parent null |
| Scaling and modular reuse | Do capabilities grow without proportional costs? | Cost per validated function; common-mode failure |

The first two experiments operationalize only constructive accessibility and deterministic state retention. Resource accounting, kinetic startup, recovery, inheritance and scaling are prospective. A practical contrast is power-on reset versus execution: a reset does not prove application readiness, just as a catalytically closed network does not prove initiation. Biological initialization here means attaining a defined functional state from a specified initial material state; biological information is not assigned a byte value. A future information metric must define the random variables, ensemble and environmental conditioning.

### 4. Computational methods
4.1 Structural startup. Species are all binary strings of lengths one through three; food is {0,1}. For each split of each longer string include ligation and reverse cleavage as distinct directed entries (40 total); identical reactants are represented by a set, so stoichiometric multiplicity is ignored. For density f, independently assign each species to catalyze each reaction with probability f/40. Draw 100 networks at each f in {0,0.5,1,2,4,8,16} with Python random.Random seeded by the string 20261202/3/{f} as formatted in reproduce.py. RAF detection iteratively computes the food closure ignoring catalysts, then removes reactions whose reactants or catalysts are unreachable until stable. CAF detection instead expands closure only when all reactants and at least one catalyst are already present. A nonempty CAF is an accessible subset; full accessibility requires a nonempty maximal RAF with the same reaction count as the maximal CAF, which is contained in the RAF. No spontaneous uncatalyzed events, concentrations, rates, competition or thermodynamics are modeled. The paired gap is the proportion of trials with an RAF but not a fully accessible RAF; Wilson intervals describe binomial sampling variability within each modeled condition, not nature. These are exploratory, not preregistered comparisons.

4.2 Chemical memory. Integrate dx/dt = 0.04 + 1.5 g x^2 - x^3 - 0.54 x with g = 1 or 0, initial x = 0.05 and 1.2, and a third trajectory starting at 0.05 receiving an instantaneous +0.5 pulse at t = 20. Use fourth-order Runge-Kutta, dt = 0.025, t = 0 to 80; repeat dt = 0.0125; compare sampled states every 0.25 time units. At g = 1 the rate law factors as -(x-0.1)(x-0.4)(x-1.0). The outer roots are stable and the middle root unstable. At g = 0 the rate is strictly decreasing on the nonnegative domain and has one positive root. Coefficients are illustrative, not fitted to chemistry; the model assumes maintained reservoirs. Feedback ablation changes the rate law, not an independently isolated physical component. Deterministic persistence is not finite-volume memory lifetime.

4.3 Verification and accessibility. The archived bitmask Python and native C++ engines agreed on 700 trials; a separate set-based Python implementation reproduced the same aggregate counts in the current work, with the same seeded ensembles. Four archived unit tests passed again. The reproduction script needs only Python standard library. CUDA comparison source is provided in the companion laboratory; it has not been compiled or executed on an NVIDIA device. No speedup or independent third-party replication is claimed.

### 5. Results

#### 5.1 Constructive startup
| Density f | RAF /100 | CAF /100 | Full RAF /100 | Gap /100 (95% Wilson CI) |
| 0 | 0 | 0 | 0 | 0 (0.0-3.7) |
| 0.5 | 18 | 12 | 12 | 6 (2.8-12.5) |
| 1 | 27 | 13 | 7 | 20 (13.3-28.9) |
| 2 | 74 | 31 | 20 | 54 (44.3-63.4) |
| 4 | 98 | 64 | 30 | 68 (58.3-76.3) |
| 8 | 100 | 84 | 80 | 20 (13.3-28.9) |
| 16 | 100 | 97 | 97 | 3 (1.0-8.5) |

#### 5.2 Chemical memory

See Figures 11–12 in the [PDF](The_Architectural_Bootstrap_v1.1.1.pdf).

#### 5.3 Interpretation of pilot results
The full-accessibility deficit peaks at density four among sampled conditions, not necessarily across the continuous parameter space. At high density both outcomes approach unity. This reproduces a distinction expected from prior RAF/CAF theory. It identifies an experimentally useful initialization metric rather than a new general law.

At g = 1, final low, high and pulsed-low trajectories were approximately 0.1, 1.0 and 1.0. At g = 0 all converged to 0.0733434561. Maximum sampled differences after halving the integration step were 9.91e-11 and 1.96e-9 respectively. This confirms numerical consistency for the selected deterministic model and illustrates memory-like state retention and switching.

### 6. Discussion and falsifiable next steps
The two models are separate: the graph does not generate the bistable reaction law. Their conjunction does not establish a self-assembling chemical memory. The design matrix makes this limitation explicit. Next, validate RAF/CAF against CatReNet and exact small graph enumeration; test alternate food sets, network distributions and held-out seeds. Then introduce kinetic rates, basal uncatalyzed pathways, energy and mass balance; compare food-only and seeded initiation and measure induction time, flux and extinction. For memory, reproduce a published kinetic benchmark and measure finite-volume switching times with stochastic simulation. A proposed v2.0 bridge would couple the structural startup and memory models through a shared, physically constrained kinetic reaction network and stochastic simulation; it is not implemented here. Compartment inheritance must await validated initialization and persistence. Test parent-offspring dependence conditional on environment and sustained response to selection. Negative results constrain the proposed architecture-first pathway. No result excludes RNA-first or coupled origin scenarios.

### 7. Conclusion
Digital-design mining is a method of generating disciplined questions, not explaining chemistry by analogy. The essential distinction is between a system that could operate and a system that can initialize under specified physical conditions. The pilot provides an accessible, reproducible starting point for studying that distinction and chemical state retention. Further independent verification, physical plausibility and specialist review are required before any claim about life's origin or scientific novelty.

### Declarations and availability
AI assistance (ChatGPT) was used in formulation, code, analysis and drafting; the human author is responsible for verification and interpretation. No human or animal subjects or wet-lab experiments. Funding: This work received no external funding. Competing interests: The author declares no competing interests. Source and reproduction materials: https://github.com/RandoSY/circuits-to-genomes/tree/main/papers/04-architectural-bootstrap/preprint-v1.1.1 . Original v0.1 and Paper 1 v14 remain preserved. This is a working methodological pilot shared for feedback, not a peer-reviewed publication.

### Outreach resources
Reader-facing explainer: https://randosy.github.io/project-atlas/atlas/circuits-to-genomes/introduction/ . Interactive teaching model: https://randosy.github.io/project-atlas/atlas/circuits-to-genomes/chemical-startup/ . Illustrations adapted from the companion Project Atlas explainer; PDP-8 photograph: Todd Dailey, Wikimedia Commons, CC BY-SA 2.0 (https://commons.wikimedia.org/wiki/File:PDP-8_at_the_Computer_History_Museum.jpg). The new illustrative model is not included in the original pilot results.

### References
[1] Hordijk W, Steel M. Detecting autocatalytic, self-sustaining sets in chemical reaction systems (2004). https://pubmed.ncbi.nlm.nih.gov/15038982/
[2] Mossel E, Steel M. Random biochemical networks: the probability of self-sustaining autocatalysis (2005). https://pubmed.ncbi.nlm.nih.gov/15652142/
[3] Huson DH, Xavier JC, Steel MA. CatReNet: interactive analysis of (auto-) catalytic reaction networks (2024). https://doi.org/10.1093/bioinformatics/btae515
[4] Schlögl F. Chemical reaction models for non-equilibrium phase transitions (1972). https://doi.org/10.1007/BF01379769
[5] Vellela M, Qian H. Stochastic dynamics and non-equilibrium thermodynamics of a bistable chemical system (2009). https://pubmed.ncbi.nlm.nih.gov/19095615/
[6] Semenov SN et al. Autocatalytic, bistable, oscillatory networks of biologically relevant organic reactions (2016). https://doi.org/10.1038/nature19776
[7] Schnitter F, Rieß B, Jandl C, Boekhoven J. Memory, switches, and an OR-port through bistability in chemically fueled crystals (2022). https://doi.org/10.1038/s41467-022-30424-2
[8] Muchowska KB, Varma SJ, Moran J. Synthesis and breakdown of universal metabolic precursors promoted by iron (2019). https://doi.org/10.1038/s41586-019-1151-1
[9] Vasas V, Szathmáry E, Santos M. Lack of evolvability in self-sustaining autocatalytic networks constraints metabolism-first scenarios for the origin of life (2010). https://doi.org/10.1073/pnas.0912628107
[10] Microchip. 8-bit AVR device reset sources. https://developerhelp.microchip.com/xwiki/bin/view/products/mcu-mpu/8-bit-avr/peripherals/reset-sources/
[11] Digital Equipment Corporation. PDP-8/A Operator’s Handbook, Chapter 6, bootstrap loaders. https://www.manualslib.com/manual/1049539/Digital-Equipment-Pdp-8-A.html
