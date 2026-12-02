# PDP-8 Information Accounting Laboratory v0.1
2 December 2026 — Paper 1 companion experiment, not a manuscript replacement.

Run `python lab.py --out results` (Python 3.10+, standard library only). The executed source is preserved here. SHA-256: 1e563eb394505ca794ded4b29b6727c5f72f0edd974a2691543615089f1d5265.

## Question
Does reuse reduce explicit instructions while redistributing resource cost and concentrating dependencies? Both implementations compute y=(7x+3) mod 4096 for 1,2,4,8,16,32 inputs. Inline repeats arithmetic; shared uses JMS, scratch storage, and indirect JMP return. The single-field PDP-8 subset implements real encodings, not full OPR, EAE, I/O or interrupts. Model uses fetch/operand/indirect memory-cycle proxy, not hardware timing.

## Executed results
420 fault-free oracle comparisons, 4,410 individual outputs, 16,272 pre-execution single-bit flips over allocated initial image words. Separate local unit tests passed (7 tests including 8,192 exhaustive single-input runs; unit-test source is in the local downloadable bundle, not this repository path yet).

| Outputs | Inline code words | Shared code words | Inline cycles | Shared cycles |
|---:|---:|---:|---:|---:|
| 1 | 13 | 17 | 21 | 29 |
| 2 | 25 | 21 | 41 | 57 |
| 4 | 49 | 29 | 81 | 113 |
| 8 | 97 | 45 | 161 | 225 |
| 16 | 193 | 77 | 321 | 449 |
| 32 | 385 | 141 | 641 | 897 |

At 32 outputs, total allocated words 449 vs 207, sparse gzip bytes 959 vs 569. Code-scope mean accepted output fraction 64.29% vs 46.23%; shared routine-only 6.40% (144 cases). All-allocated 69.16% vs 62.89%. Code-scope full success 64/4620 vs 73/1692, so different endpoints disagree. Accept only outputs from HLT-terminated runs; raw correctness also reported. Single pre-execution flips, one vector per size, 2000-step cap; unsupported opcodes stop artificially, unlike a full machine. Not equal physical fault rates, not an optimized architecture comparison. No general conservation of complexity established. Reproduce full raw CSVs using lab.py; expected fault CSV SHA-256 81cd6fc1dd22b80eb39b8ae87ccd14f5e37a8832ce47b22f944609e1fdea4123; baseline CSV fb2da8d30b9c92e150d1ee4e43e0389e878d347622949487774e91fc17173f3e.

## Next gates
Independently reproduce via SIMH or existing PDP-8 emulator; include full instruction semantics, alternative optimized code, matched budgets and runtime fault models. Biological transfer: pin JCVI-syn3A model, inventory sequence, annotations, initial molecular state, kinetics, geometry, reaction rules, environment and solver; classify provenance and shared dependencies. Test held-out protein production predictions with physically valid additions of independent inputs, fixed splits/metrics, controls, uncertainty and negative outcomes. Do not infer missing genomic bits from file size or modeling failure. No biological results yet.

This extends existing H1/H1-D dependency investigations with an instruction-level pilot. Existing papers remain unchanged; not a claim of novelty or genome insufficiency.

Sources: https://homepage.divms.uiowa.edu/~jones/pdp8/man/mri.html ; https://github.com/simh/simh/blob/master/PDP8/pdp8_cpu.c ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9985924/ ; https://github.com/Luthey-Schulten-Lab/Minimal_Cell
