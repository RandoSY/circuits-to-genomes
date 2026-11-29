# Functional Inheritance Matrix (FIM) v1.0

**Randall S. Young · Project ATLAS / From Circuits to Genomes · 28 November 2026 · prospective methodology and documentary seed matrix**

## Central research question

Which critical functional components are reflected in the next generation of hardware, in what form, and why? The object of inquiry is not simply emulating an old machine, nor tallying improvements in speed and capacity. Identify the necessary functional roles and trace their implementations, interfaces, dependencies and costs. The enduring property may be continuity of coordination rather than component identity.

## Evidence and genealogy

The LINC (1962) and PDP-8 (1965) are separate designs that converged in DEC's LINC-8 (1966) and PDP-12 (1969). That is a documented historical relationship. The COSMAC 1802/ELF (1976), Intel 8051 (1980), MSP430G2553, RP2040 and ESP32-S3 are **comparative specimens**, not a claimed chain of descent from LINC. H100 (2022) is a different workload and system boundary; compare its documented accelerator lineage (Volta, Ampere, Hopper and subsequent designs) separately. Cross-family recurrence is functional convergence or analogy, not proof of inheritance. A component's absence on a chip can mean relocation to a board or host, not disappearance of its system function.

## Five transformations

| Code | Classification | Operational meaning |
|---|---|---|
| C | Conservation | Functional contract remains recognizable under a specified boundary and workload. |
| I | Integration | Formerly separate functional components are consolidated on a shared substrate or within a subsystem. |
| S | Substitution | Different physical or logical mechanism realizes the same bounded function. |
| V | Virtualization | Software realizes an interface or behavior formerly supplied by dedicated physical machinery. |
| E | Elimination | A role is genuinely unnecessary or no longer required at the specified system boundary; absence of a component alone is insufficient. |

These labels are nonexclusive and must be assigned **per transition**, not per component forever. Use U (unknown) or N/A (outside scope) when evidence is inadequate. Record additional flags for relocation, newly acquired function, partitioning and changed contract; they are not forced into the original five classes. Conservation concerns role, not necessarily speed, precision or binary compatibility.

## Seed matrix

[Machine-readable 14-function × 8-specimen matrix](matrix.csv). This is a descriptive inventory: transformation codes summarize *candidate* patterns across the row, not adjudicated pairwise transitions. The matrix covers all ten photographed LINC console features plus processor, memory, timing and supply. Two tape transports share storage and medium-specific roles; knobs share acquisition and user input. No photograph is republished because provenance and rights are unverified.

| Function | LINC | Modern realization |
|---|---|---|
| Programmable computation | 12-bit LINC CPU | Dual Xtensa LX7 |
| Working state | Magnetic core | 512 KiB SRAM |
| Persistent program/data | Two LINCtapes | External/module flash; optional SD |
| Acquire analog signal | ADC, probe panel, knobs | 12-bit SAR ADC |
| Analog actuation | DAC | External DAC; PWM not equivalent |
| Time/sequence events | Clock and program-controlled I/O | Timers, interrupts, peripherals |
| Digital exchange/control | Probe and peripheral I/O | GPIO, UART/SPI/I2C/USB/radio |
| Inspect machine state | Register lamps | JTAG/debugger |
| Manual intervention | Console switches/buttons | GPIO or browser UI |
| Visualize output | CRT graphics | TFT or browser UI |
| Human data input | Soroban keyboard and knobs | External controls or browser |
| Specialized delegation | Tape/display/analog logic | DMA/serial/radio peripherals |
| Supply energy | Cabinet power supply | Board regulator |
| Transport removable magnetic tape | LINCtape mechanical transport | Absent in base chip |

## How to determine criticality

1. Define the required functional portfolio (e.g., capture a calibrated signal, process it, display it, control an actuator, retain and retrieve the record) and the system boundary, operating envelope and tolerances before inspecting outcomes.
2. Decompose into role, mechanism, interface, dependencies, energy/resource cost and alternatives. Separate implementation identity from behavior. Identify minimum necessary functions by dependency analysis and controlled removal or ablation; a role is critical only if removal causes a prespecified unacceptable loss without a substitute.
3. Select documented predecessor/successor pairs within a family. For cross-family comparisons explicitly mark analogy. Record source date, page/section, quoted fact or paraphrase, provenance and confidence; keep original artifacts.
4. Code each transition using C/I/S/V/E (multiple allowed), U/N/A, relocation and newly acquired flags. Independently annotate a sample; report agreement, disagreements and adjudication. Do not treat multiple AI outputs as independent sources.
5. Test the claimed role with an observable input/output contract and error, latency, throughput, energy, area, reliability, programmability and dependency metrics as appropriate. Measure costs at the same boundary. A modern ADC with different sample rate or electrical range is not automatically equivalent; an external DAC may be needed. Compare against plausible alternatives, including lost capability and counterexamples.
6. Preserve negative cases, missing data, uncertainty and versioned evidence. Publish the matrix, transition records, test scripts and raw observations using CAP (Capture → Analyze → Publish).

### Prospective measurements and falsification

Engineering hypothesis (candidate FIM-E1): within a documented lineage and fixed workload, independently established critical roles are retained or equivalently realized more often than noncritical roles. Establish criticality without using successor survival, select cohorts before testing, account for clustered roles/families, report denominators and missingness, and compare against a prespecified null or matched permutation. A contrary pattern or loss of required performance falsifies the proposed prediction for the sampled conditions. Do not treat integration as universally better; it can increase shared dependencies and common-mode liability.

For ATLAS-8: use one calibrated input-to-output contract, compare PC synthetic mode and real RP2040/MSP430 acquisition only after physical verification; then compare with native ESP32-S3 implementation. Record ADC resolution, actual range, bandwidth, sampling jitter, calibration, storage integrity, response latency and fault behavior. Validate the software-visible contract separately from electrical equivalence. Existing ATLAS IOTs are project-specific; no LINC/PDP-12 emulator or physical benchmark is claimed.

For H100: track general-purpose SM execution, register/memory hierarchy, Tensor Cores, transport and coordination; compare documented V100→A100→H100 and later transitions without conflating software compatibility or hardware measurements. See [accelerator lineage](../../architectural-lineage/2026-11-26/README.md).

## C2G implications

Paper 1 (Architectural Economy): FIM operationalizes architectural continuity and tests preservation, changing dependency structure and trade-offs. Paper 2 (peroxide management): identify system-level protective roles independently, distinguish enzyme replacement/relocation from preservation of measured peroxide response, and test perturbations with matched biological conditions. Primate enhancer FEM remains an independent companion; FIM is not equivalent to the existing assay-level FEM, and the null and mixed findings remain intact. Paper 3 (Augmented Investigator): document the investigator's move from historical specimens to an explicit comparative method; preserve independent verification, source quality and audit trails. These are proposed research directions, not new biological findings. Engineered intentional design and biological mutation, selection, drift and contingency have different causal mechanisms.

## Source register

S1 — Smithsonian, Classic LINC: https://americanhistory.si.edu/collections/object/nmah_334861 ; CHM historical account https://archive.computerhistory.org/resources/access/text/2024/06/102739347-05-0001-acc.pdf
S2 — DEC LINC-8/PDP-12 document archive: https://www.rcsri.org/library/dec-linc8/index.shtml ; Doug Jones PDP-8 FAQ: https://homepage.divms.uiowa.edu/~jones/pdp8/faqs/
S3 — RCA CDP1802 manual archive: https://www.cosmacelf.com/publications/data-sheets/ ; COSMAC ELF system: https://en.wikipedia.org/wiki/COSMAC_Elf
S4 — Intel MCS-51 user's manual (1981): https://bitsavers.trailing-edge.com/components/intel/8051/MCS-51_Users_Manual_Jan81.pdf
S5 — TI MSP430G2553: https://www.ti.com/product/MSP430G2553
S6 — Raspberry Pi RP2040: https://www.raspberrypi.com/products/rp2040/specifications/
S7 — Espressif ESP32-S3: https://www.espressif.com/en/products/socs/esp32-s3
S8 — NVIDIA Hopper architecture: https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/ ; C2G documentary lineage: ../../architectural-lineage/2026-11-26/README.md

Source links are starting points for a row-level review; not all individual claims have page-specific verification. No independent dual coding, ablation, hardware benchmark, or biological test has yet been conducted. No novelty or universal evolutionary law is asserted. The term FIM is a proposed project label, not a claim of priority.

## Publication and preservation

[ATLAS PDP-8 chapter](https://github.com/RandoSY/project-atlas/tree/main/historical-computing/atlas8-pdp8) · [LINC functional comparison](https://github.com/RandoSY/project-atlas/blob/main/historical-computing/atlas8-pdp8/docs/LINC_TO_MICROCONTROLLER.md). Retain the v1.0 source and matrix; future verified transitions belong in new versions. This is a research methodology companion, not a replacement for earlier papers or their data.
